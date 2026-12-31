"""Compare normalized evidence without changing the baseline."""
from collections import Counter
import json
import math
import sys


def require(condition):
    if not condition:
        raise ValueError


def compare(data):
    require(isinstance(data, dict))
    keys = set("schema trusted candidate complete before after retired moves".split())
    require(keys <= data.keys() <= keys | {"measure"})
    require(type(data["schema"]) is int and data["schema"] == 1 and data["complete"] is True)
    require(isinstance(data["trusted"], str) and data["trusted"].strip()
            and data["trusted"] == data["candidate"])
    for key in ("before", "after", "retired"):
        require(isinstance(data[key], list) and all(isinstance(s, str) and s.strip() for s in data[key]))
    old, now, history = (Counter(data[k]) for k in ("before", "after", "retired"))
    moves = data["moves"]
    require(isinstance(moves, dict) and len(set(moves.values())) == len(moves))
    for src, dst in moves.items():
        require(src in old and src not in now and dst in now and dst not in old
                and dst not in history and src not in history)
        old[dst] = old.pop(src)
    added = now - old
    returned = added & history
    drift = False
    if "measure" in data:
        values = data["measure"]
        require(isinstance(values, list) and len(values) == 3 and all(
            type(v) in (int, float) and math.isfinite(v) for v in values))
        base, current, tolerance = values
        require(tolerance >= 0)
        drift = current - base > tolerance
    return {"new": sorted((added - returned).elements()), "returned": sorted(returned.elements()),
            "absent": sorted((old - now).elements()), "regression": drift}


if __name__ == "__main__":
    try:
        result = compare(json.load(sys.stdin))
    except (ValueError, TypeError, OverflowError):
        print(json.dumps({"blocked": "invalid or incomparable evidence"}))
        sys.exit(2)
    print(json.dumps(result))
    sys.exit(1 if result["new"] or result["returned"] or result["regression"] else 0)
