[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [ValidateSet("Current", "Tasks1To6", "Tasks7To10", "Tasks11To13", "Tasks14To17")]
    [string]$Profile = "Current",
    [switch]$OpenBrowser,
    [switch]$NoWarmup
)

$ErrorActionPreference = "Stop"
$vmrun = "C:\Program Files\VMware\VMware Workstation\vmrun.exe"
$vmx = "D:\虚拟机\do374\foundation.vmx"
$askpass = Join-Path $PSScriptRoot "foundation-askpass.cmd"
$resetScript = Join-Path $PSScriptRoot "..\reset-vm.sh"

$requiredByProfile = @{
    Tasks1To6   = @("bastion", "git", "workstation", "hub", "servera", "serverb", "serverc")
    Tasks7To10  = @("bastion", "git", "workstation", "hub")
    Tasks11To13 = @("bastion", "git", "workstation", "hub", "servera", "serverb", "serverc", "serverf")
    Tasks14To17 = @("bastion", "git", "workstation", "hub", "controller", "servera", "serverb", "serverc", "serverf")
}
$allLabVms = @("bastion", "git", "workstation", "hub", "controller", "servera", "serverb", "serverc", "serverf")
$webByProfile = @{
    Current     = @("GitLab", "Hub", "Controller")
    Tasks1To6   = @("GitLab", "Hub")
    Tasks7To10  = @("GitLab", "Hub")
    Tasks11To13 = @("GitLab", "Hub")
    Tasks14To17 = @("GitLab", "Hub", "Controller")
}
$webUrls = @{
    GitLab     = "https://git.lab.example.com:18443"
    Hub        = "https://hub.lab.example.com:18444"
    Controller = "https://controller.lab.example.com:18445"
}

function Initialize-FoundationSsh {
    if (-not (Test-Path -LiteralPath $askpass)) {
        throw "Missing askpass helper: $askpass"
    }
    if (-not (Test-Path -LiteralPath $resetScript)) {
        throw "Missing existing course reset script: $resetScript"
    }
    $content = [System.IO.File]::ReadAllText($resetScript)
    $match = [regex]::Match($content, "sshpass -p\s+(\S+)")
    if (-not $match.Success) {
        throw "Could not read the existing foundation credential."
    }
    $env:EX374_FOUNDATION_PASS = $match.Groups[1].Value
    $env:SSH_ASKPASS = $askpass
    $env:SSH_ASKPASS_REQUIRE = "force"
    $env:DISPLAY = "localhost:0"
}

function Invoke-Foundation([string]$Command) {
    & ssh -o StrictHostKeyChecking=no -o LogLevel=ERROR -o ConnectTimeout=8 root@172.25.254.250 $Command
    if ($LASTEXITCODE -ne 0) {
        throw "Foundation SSH command failed with exit code $LASTEXITCODE."
    }
}

function Wait-Foundation {
    $deadline = (Get-Date).AddMinutes(25)
    while ((Get-Date) -lt $deadline) {
        $previousErrorAction = $ErrorActionPreference
        try {
            $ErrorActionPreference = "SilentlyContinue"
            & ssh -o StrictHostKeyChecking=no -o LogLevel=ERROR -o ConnectTimeout=5 root@172.25.254.250 "true" 2>$null
        }
        finally {
            $ErrorActionPreference = $previousErrorAction
        }
        if ($LASTEXITCODE -eq 0) {
            Write-Host "Foundation SSH is ready."
            return
        }
        Start-Sleep -Seconds 10
    }
    throw "Foundation SSH did not become ready within 12 minutes."
}

function Set-LabProfile {
    if ($Profile -eq "Current") {
        Write-Host "Profile Current: nested VM states are unchanged."
        return
    }

    $required = $requiredByProfile[$Profile]
    $toStop = @($allLabVms | Where-Object { $_ -notin $required })
    $toStart = @($required)
    $description = "start [$($toStart -join ', ')]; gracefully stop [$($toStop -join ', ')]"

    if (-not $PSCmdlet.ShouldProcess("EX374 nested VMs", $description)) {
        return
    }

    $stopList = $toStop -join " "
    $startList = $toStart -join " "
    $command = @"
set -e
for vm in $stopList; do
  if virsh domstate `"`$vm`" 2>/dev/null | grep -qx running; then
    rht-vmctl -y stop `"`$vm`"
  fi
done
for vm in $startList; do
  if ! virsh domstate `"`$vm`" 2>/dev/null | grep -qx running; then
    rht-vmctl -y start `"`$vm`"
  fi
done
virsh list --name
"@
    Write-Host "Applying $Profile. Unused VMs are stopped gracefully; no reset or restore is performed."
    Invoke-Foundation $command
}

function Wait-NestedHosts {
    if ($Profile -eq "Current") {
        return
    }
    $nestedHosts = @($requiredByProfile[$Profile] | Where-Object { $_ -eq "workstation" -or $_ -like "server*" })
    foreach ($name in $nestedHosts) {
        $deadline = (Get-Date).AddMinutes(10)
        Write-Host "Waiting for SSH on $name"
        while ((Get-Date) -lt $deadline) {
            $previousErrorAction = $ErrorActionPreference
            try {
                $ErrorActionPreference = "SilentlyContinue"
                & ssh -o StrictHostKeyChecking=no -o LogLevel=ERROR -o ConnectTimeout=8 root@172.25.254.250 "ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=5 student@$name true" 2>$null
            }
            finally {
                $ErrorActionPreference = $previousErrorAction
            }
            if ($LASTEXITCODE -eq 0) {
                Write-Host "$name SSH is ready."
                break
            }
            Start-Sleep -Seconds 5
        }
        if ($LASTEXITCODE -ne 0) {
            throw "$name SSH did not become ready within 10 minutes."
        }
    }
}

function Wait-WebEndpoint([string]$Name) {
    $url = $webUrls[$Name]
    $deadline = (Get-Date).AddMinutes(12)
    Write-Host "Waiting for $Name at $url"
    while ((Get-Date) -lt $deadline) {
        $previousErrorAction = $ErrorActionPreference
        try {
            $ErrorActionPreference = "SilentlyContinue"
            $status = & curl.exe --noproxy "*" -k -sS -o NUL -w "%{http_code}" --connect-timeout 5 --max-time 20 $url 2>$null
        }
        finally {
            $ErrorActionPreference = $previousErrorAction
        }
        if ($status -in @("200", "301", "302")) {
            Write-Host "$Name is ready (HTTP $status)."
            return $true
        }
        Start-Sleep -Seconds 5
    }
    Write-Warning "$Name did not become ready within 12 minutes."
    return $false
}

Write-Host "=== EX374 response-time launcher ==="
Write-Host "Profile: $Profile"
Initialize-FoundationSsh

$running = & $vmrun list
if ($LASTEXITCODE -ne 0) {
    throw "vmrun list failed."
}
if (-not ($running -match [regex]::Escape($vmx))) {
    Write-Host "Starting or resuming foundation. A cold start can still take about 10 minutes."
    & $vmrun start $vmx nogui
    if ($LASTEXITCODE -ne 0) {
        throw "Could not start or resume foundation."
    }
}
else {
    Write-Host "Foundation is already running; no restart is needed."
}

Wait-Foundation
Set-LabProfile
Wait-NestedHosts

if (-not $NoWarmup) {
    $failed = @()
    foreach ($name in $webByProfile[$Profile]) {
        if (-not (Wait-WebEndpoint $name)) {
            $failed += $name
        }
    }
    if ($failed.Count -gt 0) {
        throw "Web warmup incomplete: $($failed -join ', ')"
    }
}

if ($OpenBrowser) {
    foreach ($name in $webByProfile[$Profile]) {
        Start-Process $webUrls[$name]
    }
    Write-Host "Opened the selected services in the default browser, reusing its normal cache and login profile."
}

Write-Host "EX374 launcher finished successfully. The clean baseline and snapshots were not changed."
