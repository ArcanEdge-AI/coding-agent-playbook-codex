"""Match a Windows config file's permissions before writing any staging bytes."""

import ctypes as c
import msvcrt
import os
import secrets
from contextlib import contextmanager
from ctypes import wintypes as w

kernel = c.WinDLL("kernel32", use_last_error=True)
security = c.WinDLL("advapi32", use_last_error=True)
pointer = c.c_void_p
out = c.POINTER(pointer)
FILE_OBJECT = 1
OWNER_AND_DACL = 0x05
DACL_PROTECTED = 0x1000


def api(function, result, *params):
    function.restype = result
    function.argtypes = params
    return function


create = api(kernel.CreateFileW, w.HANDLE, w.LPCWSTR, w.DWORD, w.DWORD, pointer, w.DWORD, w.DWORD, w.HANDLE)
close = api(kernel.CloseHandle, w.BOOL, w.HANDLE)
free = api(kernel.LocalFree, pointer, pointer)
get_security = api(security.GetSecurityInfo, w.DWORD, w.HANDLE, w.DWORD, w.DWORD, out, out, out, out, out)
set_security = api(
    security.SetSecurityInfo, w.DWORD, w.HANDLE, w.DWORD, w.DWORD, pointer, pointer, pointer, pointer
)
get_control = api(
    security.GetSecurityDescriptorControl, w.BOOL, pointer, c.POINTER(w.WORD), c.POINTER(w.DWORD)
)
sid_size = api(security.GetLengthSid, w.DWORD, pointer)
get_ace = api(security.GetAce, w.BOOL, pointer, w.DWORD, out)


class ACL(c.Structure):
    _fields_ = [
        ("revision", w.BYTE),
        ("reserved", w.BYTE),
        ("size", w.WORD),
        ("count", w.WORD),
        ("padding", w.WORD),
    ]


class AceHeader(c.Structure):
    _fields_ = [("type", w.BYTE), ("flags", w.BYTE), ("size", w.WORD)]


@contextmanager
def permissions(handle):
    owner, acl, descriptor = pointer(), pointer(), pointer()
    error = get_security(
        handle, FILE_OBJECT, OWNER_AND_DACL, c.byref(owner), None, c.byref(acl), None, c.byref(descriptor)
    )
    if error:
        raise c.WinError(error)
    try:
        if not owner or not acl:
            raise ValueError("Cannot verify owner and DACL.")
        control = w.WORD()
        if not get_control(descriptor, c.byref(control), c.byref(w.DWORD())):
            raise c.WinError(c.get_last_error())
        # Compare ordered ACEs (including inheritance flags), ignoring allocator
        # padding and the descriptor's bookkeeping-only AUTO_INHERITED bit.
        entries = []
        for index in range(ACL.from_address(acl.value).count):
            ace = pointer()
            if not get_ace(acl, index, c.byref(ace)):
                raise c.WinError(c.get_last_error())
            entries.append(c.string_at(ace, AceHeader.from_address(ace.value).size))
        yield (c.string_at(owner, sid_size(owner)), bool(control.value & DACL_PROTECTED), tuple(entries)), acl
    finally:
        free(descriptor)


@contextmanager
def source(path):
    # READ_CONTROL, share read/write/delete, OPEN_EXISTING
    handle = create(str(path), 0x20000, 7, None, 3, 0, None)
    if handle == w.HANDLE(-1).value:
        raise c.WinError(c.get_last_error())
    try:
        with permissions(handle) as result:
            yield result
    finally:
        close(handle)


def identity(path):
    with source(path) as (key, _):
        return key


def matches_promotion(before, after):
    if before == after:
        return True
    # NTFS may protect the DACL and materialize inherited ACEs on rename.
    # Permit only that conversion, retaining the owner, order and all rights.
    owner, protected, entries = before
    if protected:
        return False
    explicit = tuple(ace[:1] + bytes([ace[1] & ~0x10]) + ace[2:] for ace in entries)
    return after == (owner, True, explicit)


@contextmanager
def sibling(path, data, expected):
    stage = path.with_name(".config-" + secrets.token_hex(16) + ".tmp")
    # CREATE_NEW, GENERIC_WRITE | READ_CONTROL | WRITE_DAC. No sharing:
    # nobody can open a reader while the empty file still has the parent ACL.
    handle = create(str(stage), 0x40060000, 0, None, 1, 0, None)
    if handle == w.HANDLE(-1).value:
        raise c.WinError(c.get_last_error())
    try:
        with source(path) as (current, acl):
            if current != expected:
                raise ValueError("Configuration permissions changed.")
            with permissions(handle) as (initial, _):
                if initial != expected:
                    protection = 0x80000000 if expected[1] else 0x20000000
                    error = set_security(handle, FILE_OBJECT, 4 | protection, None, None, acl, None)
                    if error:
                        raise c.WinError(error)
        with permissions(handle) as (actual, _):
            if actual != expected:
                raise ValueError("Cannot reproduce configuration permissions.")
        fd = msvcrt.open_osfhandle(handle, os.O_WRONLY | os.O_BINARY)
        handle = None  # The descriptor now owns the handle.
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        yield stage
    finally:
        if handle is not None:
            close(handle)
        stage.unlink(missing_ok=True)
