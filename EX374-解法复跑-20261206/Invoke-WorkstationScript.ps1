[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$ScriptPath,
    [string[]]$ArtifactPath = @()
)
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
$source = (Resolve-Path -LiteralPath $ScriptPath).Path
$remote = "/tmp/ex374-rerun-$([guid]::NewGuid().ToString('N')).sh"
$options = @("-o", "StrictHostKeyChecking=no", "-o", "LogLevel=ERROR")
$staged = @()
try {
    & scp @options $source "root@172.25.254.250:$remote"
    if ($LASTEXITCODE -ne 0) { throw "scp failed with exit code $LASTEXITCODE" }
    foreach ($artifact in $ArtifactPath) {
        $artifactSource = (Resolve-Path -LiteralPath $artifact).Path
        $name = [IO.Path]::GetFileName($artifactSource)
        $foundationArtifact = "/tmp/ex374-artifact-$([guid]::NewGuid().ToString('N'))-$name"
        $workstationArtifact = "/tmp/$name"
        & scp @options $artifactSource "root@172.25.254.250:$foundationArtifact"
        if ($LASTEXITCODE -ne 0) { throw "Artifact scp failed with exit code $LASTEXITCODE" }
        & ssh @options root@172.25.254.250 "scp -o BatchMode=yes -o StrictHostKeyChecking=no $foundationArtifact student@workstation:$workstationArtifact"
        if ($LASTEXITCODE -ne 0) { throw "Artifact staging failed with exit code $LASTEXITCODE" }
        $staged += ,@($foundationArtifact, $workstationArtifact)
    }
    $command = "ssh -o BatchMode=yes -o StrictHostKeyChecking=no student@workstation bash -s < $remote"
    & ssh @options root@172.25.254.250 $command
    if ($LASTEXITCODE -ne 0) { throw "Remote rerun failed with exit code $LASTEXITCODE" }
}
finally {
    & ssh @options root@172.25.254.250 "rm -f $remote" 2>$null
    foreach ($pair in $staged) {
        & ssh @options root@172.25.254.250 "rm -f $($pair[0]); ssh -o BatchMode=yes -o StrictHostKeyChecking=no student@workstation rm -f $($pair[1])" 2>$null
    }
}
