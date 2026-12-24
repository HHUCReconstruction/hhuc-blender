param([string]$Executable,[string[]]$Flags,[string]$Workspace,[string[]]$Views)
$ErrorActionPreference='Stop'
$project=Join-Path $Workspace 'Project'
$env:HHUC_REVIEW=Join-Path $Workspace 'Previews\Campus'
New-Item -ItemType Directory -Force -Path $env:HHUC_REVIEW | Out-Null
$known=(Get-Content -LiteralPath "$project\Content\Python\CampusViews.json" -Encoding UTF8 -Raw | ConvertFrom-Json).PSObject.Properties.Name
if(!$Views.Count){
    $Views=@($known)+@('evening--east-gate','evening--library','night--library','night--library-atrium','night--dining','night--hall','evening--weixue-entrance','night--weixue-entrance','night--weixue-lobby','night--weixue-hhu','night--weixue-classroom','night--weixue-walk')
}
$sets=[ordered]@{Campus=@();CampusEvening=@();CampusNight=@()}
foreach($key in $Views){
    $part=$key -split '--'
    if($part[-1] -notin $known){throw "Unknown view $key"}
    $map=if($part.Count -eq 1){'Campus'}elseif($part[0] -eq 'night'){'CampusNight'}elseif($part[0] -eq 'evening'){'CampusEvening'}else{throw "Unknown time $key"}
    $sets[$map]+=$key
}
foreach($map in $sets.Keys){
    if(!$sets[$map].Count){continue}
    if(!(Test-Path "$project\Content\HHUC\Maps\$map.umap")){throw "Missing $map"}
    $env:HHUC_VIEWS=$sets[$map] -join ','
    $argsGame=@($Flags[0],"/Game/HHUC/Maps/$map",'-game','-RenderOffscreen','-unattended',
        '-windowed','-ResX=1600','-ResY=1000','-dx12','-NoScreenMessages',
        '-ExecCmds="t.MaxFPS 60,defer defer defer py __import__(''hhuc_review'').start()"')+$Flags[1..($Flags.Length-1)]
    $start=Get-Date
    $p=Start-Process -FilePath $Executable -ArgumentList $argsGame -WorkingDirectory $project -WindowStyle Hidden -PassThru
    # Cycles may share the GPU during a review. Give each newly completed
    # screenshot a fresh timeout, but never count files from a previous run.
    $completed=0
    while(!$p.WaitForExit(360000)){
        $ready=@(foreach($key in $sets[$map]){
            $shot=Get-Item -LiteralPath "$env:HHUC_REVIEW\$key.png" -ErrorAction SilentlyContinue
            if($shot -and $shot.Length -ge 1024 -and $shot.LastWriteTime -ge $start){$key}
        })
        if($ready.Count -le $completed){throw "No new screenshots for $map in six minutes (PID $($p.Id))"}
        $completed=$ready.Count
    }
    if($p.ExitCode){throw "Capture failed ($($p.ExitCode))"}
    foreach($key in $sets[$map]){
        $f=Get-Item -LiteralPath "$env:HHUC_REVIEW\$key.png"
        if($f.Length -lt 1024 -or $f.LastWriteTime -lt $start){throw "Missing screenshot $key"}
        Write-Output "UE $map $key"
    }
}
