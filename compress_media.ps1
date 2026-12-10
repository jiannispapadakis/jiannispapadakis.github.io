# compress_media.ps1
# Run from the site folder (the one that contains the "images" folder).
# Creates "images_web" with web-ready copies. Your originals in "images" are NOT touched.
#   .wav            -> .mp3 (320 kbps, stereo)
#   .gif            -> .mp4 (silent, max 480 px wide; the site plays it as a looping "gif")
#   .mov            -> .mp4 (H.264, max 480 px wide)
#   .mp4 > 90 MB    -> smaller .mp4 (H.264, max 480 px wide), same file name
#   everything else -> copied as is
$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot "images"
$dst = Join-Path $PSScriptRoot "images_web"
$limitMB  = 90     # mp4 files bigger than this get compressed
$maxWidth = 480    # maximum width in pixels (change this number if you want sharper video)

if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "ffmpeg was not found. Install it first (winget install Gyan.FFmpeg), then close and reopen this window." -ForegroundColor Red
    exit 1
}
if (-not (Test-Path $src)) {
    Write-Host "Folder 'images' not found next to this script." -ForegroundColor Red
    exit 1
}
New-Item -ItemType Directory -Force -Path $dst | Out-Null
$vf = "scale='min($maxWidth,iw)':-2"

foreach ($f in Get-ChildItem $src -File) {
    $ext = $f.Extension.ToLower()
    $sizeMB = [math]::Round($f.Length / 1MB, 1)
    if ($ext -eq ".wav") {
        $out = Join-Path $dst ($f.BaseName + ".mp3")
        Write-Host "AUDIO  $($f.Name) ($sizeMB MB) -> $($f.BaseName).mp3"
        ffmpeg -y -loglevel error -i $f.FullName -ac 2 -codec:a libmp3lame -b:a 320k $out
        if ($LASTEXITCODE -ne 0) { Write-Host "  FAILED: $($f.Name)" -ForegroundColor Red }
    }
    elseif ($ext -eq ".gif") {
        $out = Join-Path $dst ($f.BaseName + ".mp4")
        Write-Host "GIF    $($f.Name) ($sizeMB MB) -> $($f.BaseName).mp4  (this can take a while)"
        ffmpeg -y -loglevel error -i $f.FullName -vf $vf -c:v libx264 -crf 26 -preset medium -pix_fmt yuv420p -an -movflags +faststart $out
        if ($LASTEXITCODE -ne 0) { Write-Host "  FAILED: $($f.Name)" -ForegroundColor Red }
    }
    elseif ($ext -eq ".mov" -or ($ext -eq ".mp4" -and $sizeMB -gt $limitMB)) {
        $out = Join-Path $dst ($f.BaseName + ".mp4")
        Write-Host "VIDEO  $($f.Name) ($sizeMB MB) -> $($f.BaseName).mp4  (this can take a while)"
        ffmpeg -y -loglevel error -i $f.FullName -vf $vf -c:v libx264 -crf 25 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $out
        if ($LASTEXITCODE -ne 0) { Write-Host "  FAILED: $($f.Name)" -ForegroundColor Red }
    }
    else {
        Write-Host "COPY   $($f.Name) ($sizeMB MB)"
        Copy-Item $f.FullName (Join-Path $dst $f.Name) -Force
    }
}

Write-Host ""
Write-Host "=== Result (images_web) ===" -ForegroundColor Cyan
$total = 0
foreach ($f in Get-ChildItem $dst -File | Sort-Object Length -Descending) {
    $mb = [math]::Round($f.Length / 1MB, 1)
    $total += $f.Length
    if ($mb -gt 95) { Write-Host ("{0,8} MB  {1}   <-- STILL TOO BIG FOR GITHUB" -f $mb, $f.Name) -ForegroundColor Yellow }
    else            { Write-Host ("{0,8} MB  {1}" -f $mb, $f.Name) }
}
Write-Host ("TOTAL: {0} MB (aim for under ~900 MB)" -f [math]::Round($total / 1MB, 1))
Write-Host ""
Write-Host "Next: rename 'images' to 'images_old' and rename 'images_web' to 'images'."
