param(
    [ValidateSet('Stage','Import','Day','Evening','Night','Editor','Export','Verify','Surfaces','Capture')]
    [string]$Mode='Day',
    [string]$Workspace='H:\HHUC-UE',
    [string]$Engine='H:\UE5\UE_5.9',
    [string]$Blender='D:\Blender\blender.exe',
    [string[]]$Views=@()
)
$ErrorActionPreference='Stop'
$Workspace=[IO.Path]::GetFullPath($Workspace)
$Engine=[IO.Path]::GetFullPath($Engine)
if ($Workspace -match '^C:' -or $Engine -match '^C:') {throw 'Use a non-system drive.'}
$project=Join-Path $Workspace 'Project'
$cache=Join-Path $Workspace 'Cache'
$env:TMP=$env:TEMP=Join-Path $Workspace 'Temp'
$env:HHUC_EXCHANGE=Join-Path $Workspace 'Exchange\Library'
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
Copy-Item -LiteralPath "$PSScriptRoot\roam\hhuc_roam.py" -Destination $roam -Force
Copy-Item -LiteralPath "$PSScriptRoot\roam\CopyScreenshot.ps1" -Destination $env:HHUC_SCRIPT -Force
if ($Mode -eq 'Stage') {return}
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
$log="$project\Saved\Logs\HHUC-$Mode.log"
$flags=@(('"{0}"' -f $uproject),'-nosplash','-NoSound','-NoP4','-NoLiveCoding','-NoEpicPortal',
    '-ini:EditorPerProjectUserSettings:[/Script/ModelContextProtocol.ModelContextProtocolSettings]:bAutoStartServer=False',
    ('-LocalDataCachePath="{0}"' -f $env:UE_DDC),('-ZenDataPath="{0}"' -f $env:HHUC_ZEN),
    ('-UserDir="{0}"' -f $env:HHUC_USER),('-AbsLog="{0}"' -f $log))
if ($Mode -eq 'Import') {
    $exe="$Engine\Engine\Binaries\Win64\UnrealEditor-Cmd.exe"
    $script="$env:HHUC_SCRIPT\assemble.py"
    $flags+=@('-run=pythonscript',('-script="{0}"' -f $script),'-unattended','-nullrhi','-NoSplash','-NoAudio',
        '-NoShaderCompile','-NoAssetRegistryCache','-nopause','-NoPythonPipInstall')
    $p=Start-Process -FilePath $exe -ArgumentList $flags -WindowStyle Hidden -PassThru -Wait
    if ($p.ExitCode -ne 0) {throw "UE $Mode failed ($($p.ExitCode)). Log: $log"}
    foreach ($map in 'Library','Evening','Night') {
        if (!(Test-Path "$project\Content\HHUC\Maps\$map.umap")) {throw "Missing map, see $log"}
    }
    return
}
if ($Mode -eq 'Capture') {
    & "$PSScriptRoot\Capture.ps1" -Executable $exe -Flags $flags -Workspace $Workspace -Views $Views
    return
}
if ($Mode -ne 'Editor') {
    $map=if($Mode -eq 'Day'){'Library'}else{$Mode}
    if (!(Test-Path "$project\Content\HHUC\Maps\$map.umap")) {throw 'Run Import first.'}
    $fov=if($Mode -eq 'Day'){'80.14'}else{'73.74'}
    $flags=@($flags[0],"/Game/HHUC/Maps/$map",'-game','-windowed','-ResX=1600','-ResY=1000','-dx12','-NoScreenMessages',('-ExecCmds="FOV {0},t.MaxFPS 60,defer defer defer py __import__(''hhuc_roam'').start()"' -f $fov))+$flags[1..($flags.Length-1)]
}
Start-Process -FilePath $exe -ArgumentList $flags -WorkingDirectory $project
