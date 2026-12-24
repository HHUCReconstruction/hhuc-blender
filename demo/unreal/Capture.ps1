# Called by Launch.ps1 after staging the project and redirecting caches.
param([string]$Executable,[string[]]$Flags,[string]$Workspace,[string[]]$Views)
$ErrorActionPreference='Stop'
$project=Join-Path $Workspace 'Project'
$directory=Join-Path $Workspace 'Previews'
New-Item -ItemType Directory -Force -Path $directory | Out-Null
# Reuse the actual free-roam key bindings, including horizontal FOV.
$poses=@{}
foreach ($line in Get-Content -LiteralPath "$project\Config\DefaultInput.ini") {
    if ($line -match 'Key=(\w+),Command="(BugItGo [^|]+) \| (FOV [^"]+)"') {
        $poses[$Matches[1]]=@($Matches[2],$Matches[3])
    }
}
$maps=[ordered]@{
    Library=[ordered]@{cover='U';hatch='Y';northdrain='N';street='One';
        atrium='Six';desks='L';gallery='Four';room='I';
        stair='Three';landing='P';entrance='Two';north='Nine'}
    Night=[ordered]@{night='Zero';upper='J';inside='K';wing='O';
        tower='H';westglass='B';eastglass='M'}
    Evening=[ordered]@{dusk='Zero'}
}
$known=foreach($entries in $maps.Values){$entries.Keys}
foreach($key in $Views){if($key -notin $known){throw "Unknown view $key"}}
foreach($map in $maps.Keys){
    $keys=@($maps[$map].Keys | Where-Object {!$Views.Count -or $_ -in $Views})
    if(!$keys.Count){continue}
    if(!(Test-Path "$project\Content\HHUC\Maps\$map.umap")){throw 'Run Import first.'}
    # Limit each batch so the deferred commands fit a Windows command line.
    for($first=0;$first -lt $keys.Count;$first+=4){
        $batch=@($keys | Select-Object -Skip $first -First 4)
        $cmd='FOV 73.74,t.MaxFPS 60'
        $time=15
        $files=@{}
        foreach($key in $batch){
            $pos=$poses[$maps[$map][$key]]
            if(!$pos){throw "No camera for $key"}
            $file=Join-Path $env:TEMP ("shot-"+[guid]::NewGuid().ToString('N')+".png")
            $files[$key]=$file
            $cmd+=','+('defer '*$time)+$pos[0]+','+('defer '*($time+1))+$pos[1]
            $target=$file.Replace('\','/')
            if($target.Contains(' ')){$target='"'+$target+'"'}
            $cmd+=','+('defer '*($time+76))+'shot filename='+$target+' -nosuffix'
            $time+=80
        }
        $cmd+=','+('defer '*($time+8))+'quit'
        $argsGame=@($Flags[0],"/Game/HHUC/Maps/$map",'-game','-RenderOffscreen',
            '-unattended','-windowed','-ResX=1600','-ResY=1000','-dx12','-NoScreenMessages',
            ('-ExecCmds="'+$cmd.Replace('"','\"')+'"'))+$Flags[1..($Flags.Length-1)]
        $proc=Start-Process -FilePath $Executable -ArgumentList $argsGame -WorkingDirectory $project -WindowStyle Hidden -PassThru
        if(!$proc.WaitForExit(240000)){throw "Capture process $($proc.Id) still running"}
        if($proc.ExitCode){throw "Capture failed ($($proc.ExitCode))"}
        foreach($key in $batch){
            if((Get-Item -LiteralPath $files[$key]).Length -lt 1024){throw "Invalid screenshot $key"}
            Move-Item -Force -LiteralPath $files[$key] -Destination "$directory\ue-$key.png"
            Write-Output "UE $map $key"
        }
    }
}
