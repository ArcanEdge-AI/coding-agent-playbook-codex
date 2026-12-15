param(
  [switch]$Diagnose,
  [switch]$RepairConfig,
  [switch]$PreferMxc,
  [switch]$Full,
  [switch]$SupportOnly,
  [switch]$DryRun,
  [switch]$WithPstack,
  [switch]$WithoutPstack,
  [switch]$KeepConfig,
  [switch]$VerifySkills,
  [switch]$BundledSkills
)

$ErrorActionPreference = "Stop"

if ($Full -and $SupportOnly) {
  throw "Choose either -Full or -SupportOnly, not both. Full mode is the default for installs and updates."
}

$Installer = Join-Path $PSScriptRoot "install.py"
$InstallerArgs = @($Installer)
if ($Diagnose) { $InstallerArgs += "--diagnose" }
if ($RepairConfig) { $InstallerArgs += "--repair-config" }
if ($PreferMxc) { $InstallerArgs += "--prefer-mxc" }
if ($Full) { $InstallerArgs += "--full" }
if ($SupportOnly) { $InstallerArgs += "--support-only" }
if ($DryRun) { $InstallerArgs += "--dry-run" }
if ($BundledSkills) { $InstallerArgs += "--bundled-skills" }

if ($WithPstack) { $InstallerArgs += "--with-pstack" }
if ($WithoutPstack) { $InstallerArgs += "--without-pstack" }
if ($KeepConfig) { $InstallerArgs += "--keep-config" }
if ($VerifySkills) { $InstallerArgs += "--verify-skills" }

$Launchers = @(
  @{ Command = "py"; Prefix = @("-3") },
  @{ Command = "python"; Prefix = @() },
  @{ Command = "python3"; Prefix = @() }
)

foreach ($Launcher in $Launchers) {
  $Command = Get-Command $Launcher.Command -ErrorAction SilentlyContinue
  if (-not $Command) { continue }

  $PrefixArgs = @($Launcher.Prefix)
  & $Command.Source @PrefixArgs @InstallerArgs
  exit $LASTEXITCODE
}

throw "Python 3.8 or newer is required. Install it or run install/install.py with a compatible interpreter."
