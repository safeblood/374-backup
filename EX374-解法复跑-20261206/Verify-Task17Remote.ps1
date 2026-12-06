[CmdletBinding()]
param()
$ErrorActionPreference = "Stop"
$root = Resolve-Path (Join-Path $PSScriptRoot "..")
$content = [IO.File]::ReadAllText((Join-Path $root "reset-vm.sh"))
$match = [regex]::Match($content, "sshpass -p\s+(\S+)")
if (-not $match.Success) { throw "Could not read the existing foundation credential." }
$env:EX374_FOUNDATION_PASS = $match.Groups[1].Value
$askpass = Get-ChildItem -LiteralPath $root -Recurse -Filter "foundation-askpass.cmd" -File | Select-Object -First 1
if (-not $askpass) { throw "Could not locate the existing askpass helper." }
$env:SSH_ASKPASS = $askpass.FullName
$env:SSH_ASKPASS_REQUIRE = "force"
$env:DISPLAY = "localhost:0"
$options = @("-o", "StrictHostKeyChecking=no", "-o", "LogLevel=ERROR", "-o", "ConnectTimeout=10")
function Invoke-Workstation([string]$Command) {
    & ssh @options root@172.25.254.250 "ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 student@workstation $Command"
    if ($LASTEXITCODE -ne 0) { throw "Command failed with exit code $LASTEXITCODE`: $Command" }
}
$static = Invoke-Workstation "ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@servera 'cat /etc/motd.d/todays_message'"
if (($static -join "`n") -ne 'The sun goes down, and then the moon comes  up') { throw "Static content mismatch: $static" }
Write-Output "STATIC_CONTENT=$static"
$dynamic = Invoke-Workstation "ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@serverf 'cat /etc/issue.d/todays_issue'"
if (($dynamic -join "`n") -ne 'After the moon goes down, the sun comes up') { throw "Dynamic content mismatch: $dynamic" }
Write-Output "DYNAMIC_CONTENT=$dynamic"
$accounts = @(
    Invoke-Workstation "ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@servera getent passwd jeff"
    Invoke-Workstation "ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@servera getent passwd jane"
    Invoke-Workstation "ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=10 root@servera getent passwd jack"
)
Write-Output "USER_ACCOUNTS"
$accounts | ForEach-Object { Write-Output $_ }
$joined = $accounts -join "`n"
if (-not ($joined -match 'jeff:x:1234:')) { throw "jeff uid mismatch" }
if (-not ($joined -match 'jane:x:3456:')) { throw "jane uid mismatch" }
if (-not ($joined -match 'jack:x:7890:')) { throw "jack uid mismatch" }
Write-Output "RERUN_TASK17_REMOTE_VERIFIED"
