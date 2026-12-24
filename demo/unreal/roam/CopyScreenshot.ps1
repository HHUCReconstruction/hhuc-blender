# Only invoked by the explicit "capture and copy" button.
param([Parameter(Mandatory=$true)][string]$ImagePath)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
$source=[System.Drawing.Image]::FromFile($ImagePath)
try {
    $picture=[System.Drawing.Bitmap]::new($source)
    try {
        [System.Windows.Forms.Clipboard]::SetImage($picture)
    } finally { $picture.Dispose() }
} finally { $source.Dispose() }
