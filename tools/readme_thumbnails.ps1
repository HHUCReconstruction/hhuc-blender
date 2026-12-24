# Rebuild only the thumbnails used in the homepage tables. Originals stay intact.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName PresentationCore
$root = Split-Path -Parent $PSScriptRoot
$renders = Join-Path $root 'docs\renders'
$thumbs = Join-Path $root 'docs\thumbs'
New-Item -ItemType Directory -Path $thumbs -Force | Out-Null
$pattern = '\[!\[[^\]]*\]\(docs/thumbs/([\w-]+)\.jpg\)\]\(docs/renders/\1\.(jpg|png)\)'
$count = 0
foreach ($line in Get-Content -LiteralPath (Join-Path $root 'README.md') -Encoding UTF8) {
    # A link to the thumbnail directory in the instructions is not an image.
    if ($line -notmatch '!\[[^\]]*\]\(docs/thumbs/') { continue }
    $images = [regex]::Matches($line, $pattern)
    if ($images.Count -ne [regex]::Matches($line, 'docs/thumbs/').Count) {
        throw "Thumbnail and render names must match on this line: $line"
    }
    $width = if ($images.Count -eq 3) { 640 } else { 920 }
    foreach ($item in $images) {
        $name = $item.Groups[1].Value
        $source = Join-Path $renders ($name + '.' + $item.Groups[2].Value)
        $bitmap = [Windows.Media.Imaging.BitmapImage]::new()
        $bitmap.BeginInit()
        $bitmap.CacheOption = [Windows.Media.Imaging.BitmapCacheOption]::OnLoad
        $bitmap.CreateOptions = [Windows.Media.Imaging.BitmapCreateOptions]::IgnoreImageCache
        $bitmap.DecodePixelWidth = $width
        $bitmap.UriSource = [Uri]::new($source)
        $bitmap.EndInit()
        $jpeg = [Windows.Media.Imaging.JpegBitmapEncoder]::new()
        $jpeg.QualityLevel = 90
        $jpeg.Frames.Add([Windows.Media.Imaging.BitmapFrame]::Create($bitmap))
        $stream = [IO.File]::Create((Join-Path $thumbs "$name.jpg"))
        try { $jpeg.Save($stream) } finally { $stream.Dispose() }
        $count++
    }
}
Write-Output "Wrote $count README thumbnails."
