# Rebuild linked previews from the originals. A shared image uses the widest requested size.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationCore
$root = Split-Path -Parent $PSScriptRoot
$renders = Join-Path $root 'docs\renders'
$thumbs = Join-Path $root 'docs\thumbs'
New-Item -ItemType Directory -Path $thumbs -Force | Out-Null
$jobs = @{}
foreach ($page in 'README.md', 'docs\yingcai.md', 'docs\campus.md') {
    $prefix = if ($page -eq 'README.md') { 'docs/' } else { '' }
    $pattern = '\[!\[[^\]]*\]\(' + $prefix + 'thumbs/([\w-]+)\.jpg\)\]\(' + $prefix + 'renders/\1\.(jpg|png)\)'
    foreach ($line in Get-Content -LiteralPath (Join-Path $root $page) -Encoding UTF8) {
        if ($line -notmatch '!\[[^\]]*\]\((?:docs/)?thumbs/') { continue }
        $images = [regex]::Matches($line, $pattern)
        if ($images.Count -ne [regex]::Matches($line, 'thumbs/').Count) {
            throw "Thumbnail and render names must match in $page on line $line"
        }
        $width = if ($images.Count -eq 3) { 640 } else { 920 }
        foreach ($item in $images) {
            $name = $item.Groups[1].Value
            $source = Join-Path $renders ($name + '.' + $item.Groups[2].Value)
            if ($jobs.ContainsKey($name)) {
                if ($jobs[$name].Source -ne $source) { throw "Multiple sources for $name" }
                if ($jobs[$name].Width -ge $width) { continue }
            }
            $jobs[$name] = @{ Source = $source; Width = $width }
        }
    }
}
foreach ($name in $jobs.Keys) {
    $bitmap = [Windows.Media.Imaging.BitmapImage]::new()
    $bitmap.BeginInit()
    $bitmap.CacheOption = [Windows.Media.Imaging.BitmapCacheOption]::OnLoad
    $bitmap.CreateOptions = [Windows.Media.Imaging.BitmapCreateOptions]::IgnoreImageCache
    $bitmap.DecodePixelWidth = $jobs[$name].Width
    $bitmap.UriSource = [Uri]::new($jobs[$name].Source)
    $bitmap.EndInit()
    $jpeg = [Windows.Media.Imaging.JpegBitmapEncoder]::new()
    $jpeg.QualityLevel = 90
    $jpeg.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($bitmap))
    $stream = [IO.File]::Create((Join-Path $thumbs "$name.jpg"))
    try { $jpeg.Save($stream) } finally { $stream.Dispose() }
}
Write-Output "Wrote $($jobs.Count) gallery thumbnails."
