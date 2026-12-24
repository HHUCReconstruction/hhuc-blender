param(
    [ValidateSet('Stage','Prime','Check','Import','Daylight','Day','Evening','Night','Editor','Export','Verify','Surfaces','Capture','Compare')]
    [string]$Mode='Day',
    [string]$Workspace='H:\HHUC-UE',
    [string]$Engine='H:\UE5\UE_5.9',
    [string]$Blender='D:\Blender\blender.exe',
    [switch]$Campus,
    [string[]]$Views=@()
)
$ErrorActionPreference='Stop'
$Workspace=[IO.Path]::GetFullPath($Workspace)
$Engine=[IO.Path]::GetFullPath($Engine)
if ($Workspace -match '^C:' -or $Engine -match '^C:') {throw 'Use a non-system drive.'}
$project=Join-Path $Workspace 'Project'
$cache=Join-Path $Workspace 'Cache'
$env:TMP=$env:TEMP=Join-Path $Workspace 'Temp'
$env:HHUC_CAMPUS=if($Campus){'1'}else{'0'}
$scope=if($Campus){'Campus'}else{'Library'}
$env:HHUC_EXCHANGE=Join-Path $Workspace "Exchange\$scope"
$env:PYTHONDONTWRITEBYTECODE='1'
$env:UE_DDC=Join-Path $cache 'DDC'
[Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',$env:UE_DDC,'Process')
$env:HHUC_ZEN=Join-Path $cache 'Zen'
[Environment]::SetEnvironmentVariable('UE-ZenDataPath',$env:HHUC_ZEN,'Process')
$env:BLENDER_USER_RESOURCES=Join-Path $cache 'Blender'
$env:PYTHONPYCACHEPREFIX=Join-Path $cache 'PyCache'
$env:CUDA_CACHE_PATH=Join-Path $cache 'CUDA'
$env:HHUC_USER=Join-Path $cache 'User'
$env:HHUC_SCRIPT=Join-Path $project 'Pipeline'
$env:HHUC_SHOTS=Join-Path $Workspace 'Screenshots'
$roam=Join-Path $project 'Content\Python'
foreach ($p in @($env:TEMP,$env:UE_DDC,$env:HHUC_ZEN,$env:HHUC_USER,$env:HHUC_SCRIPT,
    $roam,$env:HHUC_SHOTS,"$project\Content","$project\Config","$project\Saved\Logs","$Workspace\Exchange")) {
    New-Item -ItemType Directory -Force -Path $p | Out-Null
}
$uproject=Join-Path $project 'HHUCLibrary.uproject'
Copy-Item -LiteralPath "$PSScriptRoot\HHUCLibrary.uproject" -Destination $uproject -Force
Copy-Item "$PSScriptRoot\Config\*.ini" -Destination "$project\Config" -Force
Copy-Item "$PSScriptRoot\*.py" -Destination $env:HHUC_SCRIPT -Force
Copy-Item "$PSScriptRoot\roam\*.py" -Destination $roam -Force
Copy-Item -LiteralPath "$PSScriptRoot\roam\CampusViews.json" -Destination $roam -Force
Copy-Item -LiteralPath "$PSScriptRoot\roam\CopyScreenshot.ps1" -Destination $env:HHUC_SCRIPT -Force
if ($Mode -eq 'Stage') {return}
if (!$Campus -and $Mode -in 'Check','Prime','Compare') {throw 'This mode requires -Campus.'}
if ($Mode -eq 'Compare') {
    $known=(Get-Content -LiteralPath "$roam\CampusViews.json" -Encoding UTF8 -Raw | ConvertFrom-Json).PSObject.Properties.Name
    if (!$Views.Count){$Views=@($known)}
    foreach ($view in $Views){if ($view -notin $known){throw "Unknown view $view"}}
    & $Blender --factory-startup -b "$PSScriptRoot\..\..\build\HHUC.blend" --python-exit-code 80 -P "$PSScriptRoot\compare_blender.py" '--' @Views
    if ($LASTEXITCODE) {throw "Blender failed $LASTEXITCODE"}
    return
}
if ($Mode -in 'Export','Verify','Surfaces') {
    $env:HHUC_SURFACES_ONLY=if ($Mode -eq 'Surfaces') {'1'} else {'0'}
    $flags=@('--factory-startup','-b')
    if ($Mode -ne 'Verify') {$flags+=@("$PSScriptRoot\..\..\build\HHUC.blend"); $script='export_library.py'}
    else {$script='verify_exchange.py'}
    & $Blender @flags --python-exit-code 80 -P "$PSScriptRoot\$script"
    if ($LASTEXITCODE) {throw "Blender failed $LASTEXITCODE"}
    return
}
$version=Get-Content -LiteralPath "$Engine\Engine\Build\Build.version" -Raw | ConvertFrom-Json
if ($version.MajorVersion -ne 5 -or $version.MinorVersion -ne 9) {throw 'Expected UE 5.9'}
$exe="$Engine\Engine\Binaries\Win64\UnrealEditor.exe"
$log="$project\Saved\Logs\HHUC-$scope-$Mode.log"
$env:HHUC_PHASE=$Mode
$flags=@(('"{0}"' -f $uproject),'-nosplash','-NoSound','-NoP4','-NoLiveCoding','-NoEpicPortal',
    '-ini:EditorPerProjectUserSettings:[/Script/ModelContextProtocol.ModelContextProtocolSettings]:bAutoStartServer=False',
    ('-LocalDataCachePath="{0}"' -f $env:UE_DDC),('-ZenDataPath="{0}"' -f $env:HHUC_ZEN),
    ('-UserDir="{0}"' -f $env:HHUC_USER),('-AbsLog="{0}"' -f $log))
if ($Mode -in 'Prime','Import','Check','Daylight') {
    $exe="$Engine\Engine\Binaries\Win64\UnrealEditor-Cmd.exe"
    $script="$env:HHUC_SCRIPT\assemble.py"
    $flags+=@('-run=pythonscript',('-script="{0}"' -f $script),'-unattended','-nullrhi','-NoSplash','-NoAudio',
        '-NoShaderCompile','-NoAssetRegistryCache','-nopause','-NoPythonPipInstall')
    do {
        $p=Start-Process -FilePath $exe -ArgumentList $flags -WindowStyle Hidden -PassThru
        $p.WaitForExit()
        if ($p.ExitCode -ne 0) {throw "UE $Mode failed ($($p.ExitCode)). Log: $log"}
    } while ($Mode -eq 'Prime' -and (Get-Content -LiteralPath "$env:HHUC_EXCHANGE\batch.txt" -Raw) -eq 'more')
    if ($Mode -in 'Prime','Daylight') {return}
    $levels=if($Campus){'Campus','CampusEvening','CampusNight'}else{'Library','Evening','Night'}
    foreach ($map in $levels) {
        if (!(Test-Path "$project\Content\HHUC\Maps\$map.umap")) {throw "Missing map, see $log"}
    }
    return
}
if ($Mode -eq 'Capture') {
    $capture=if($Campus){'CaptureCampus.ps1'}else{'Capture.ps1'}
    & "$PSScriptRoot\$capture" -Executable $exe -Flags $flags -Workspace $Workspace -Views $Views
    return
}
if ($Mode -eq 'Editor' -and $Campus) {
    if (!(Test-Path "$project\Content\HHUC\Maps\Campus.umap")) {throw 'Campus map has not finished building yet.'}
    $flags=@($flags[0],'/Game/HHUC/Maps/Campus')+$flags[1..($flags.Length-1)]
}
if ($Mode -ne 'Editor') {
    $map=if($Mode -eq 'Day'){$scope}elseif($Campus){"Campus$Mode"}else{$Mode}
    if (!(Test-Path "$project\Content\HHUC\Maps\$map.umap")) {throw 'Run Import first.'}
    $fov=if($Campus){'73'}elseif($Mode -eq 'Day'){'80.14'}else{'73.74'}
    $flags=@($flags[0],"/Game/HHUC/Maps/$map",'-game','-windowed','-ResX=1600','-ResY=1000','-dx12','-NoScreenMessages',('-ExecCmds="FOV {0},t.MaxFPS 60,defer defer defer py __import__(''hhuc_roam'').start()"' -f $fov))+$flags[1..($flags.Length-1)]
}
Start-Process -FilePath $exe -ArgumentList $flags -WorkingDirectory $project
