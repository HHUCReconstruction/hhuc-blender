param([string]$Workspace='H:\HHUC-UE',[string]$Python='D:\Blender\5.3\python\bin\python.exe')
$ErrorActionPreference='Stop'
if ([IO.Path]::GetFullPath($Workspace) -match '^C:'){throw 'Use a non-system drive.'}
$env:TEMP=$env:TMP=Join-Path $Workspace 'Temp'
$env:PYTHONUTF8='1'
$folder=Join-Path $Workspace 'Previews\Campus'
& $Python -B "$PSScriptRoot\campus_gallery.py" $folder
if ($LASTEXITCODE) {throw 'Missing campus screenshots.'}
New-Item -ItemType Directory -Path "$folder\refs" -Force | Out-Null
Add-Type -AssemblyName PresentationCore
$refs=Get-Content -LiteralPath "$folder\photo-paths.json" -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($item in $refs.PSObject.Properties){
    $target=Join-Path $folder $item.Name
    if ((Test-Path -LiteralPath $target) -and ((Get-Item -LiteralPath $target).LastWriteTime -ge (Get-Item -LiteralPath $item.Value).LastWriteTime)){continue}
    $img=New-Object System.Windows.Media.Imaging.BitmapImage
    $img.BeginInit()
    $img.DecodePixelWidth=960
    $img.CacheOption=[System.Windows.Media.Imaging.BitmapCacheOption]::OnLoad
    $img.UriSource=[Uri]::new($item.Value)
    $img.EndInit()
    $img.Freeze()
    $encoder=New-Object System.Windows.Media.Imaging.JpegBitmapEncoder
    $encoder.QualityLevel=88
    $encoder.Frames.Add([System.Windows.Media.Imaging.BitmapFrame]::Create($img))
    $out=[IO.File]::Create($target)
    try { $encoder.Save($out) } finally { $out.Dispose() }
}
& $Python -B "$PSScriptRoot\campus_gallery.py" $folder
if ($LASTEXITCODE) {throw 'Gallery failed.'}
