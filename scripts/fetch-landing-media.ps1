# Télécharge les médias du design COMPUTE (blob Vercel) vers static/images et static/videos.
# Usage : depuis la racine du repo —  pwsh ./scripts/fetch-landing-media.ps1

$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

New-Item -ItemType Directory -Force -Path "static\images", "static\videos" | Out-Null

$urls = @{
  "static\images\tree.png"              = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/tree-uAia6REvB137CQyHFCf0za3O6h2zKO.png"
  "static\images\world.png"             = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/world-3i68QNWJwmO7W19ztZWbevAwJQHzYL.png"
  "static\images\connection.png"        = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/connection-KeJwWPQvn6l0a7C48tCARYtNEdC92H.png"
  "static\images\features-side.png"     = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Upscaled%20Image%20%2812%29-ng3RrNnsPMJ5CrtOjcPTmhHg01W11q.png"
  "static\images\developers-side.png"   = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Upscaled%20Image%20%2813%29-OQ2DiR3ElVsUg8kTvTL1kC5A3Q6maM.png"
  "static\images\footer-banner.png"     = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/Upscaled%20Image%20%2810%29-UnDKstODkIENp5xqTYUEpt0Sm8tNOw.png"
  "static\images\metrics-graph.png"     = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/real-time-graph-INFmn3u0MlUwvNPynoIhwxtPaPjxM5.png"
  "static\videos\bg-hero.mp4"           = "https://hebbkx1anhila5yf.public.blob.vercel-storage.com/bg-hero-0BnFGdr81Ifnj3WbBZoNt1KE4D5DMT.mp4"
}

foreach ($pair in $urls.GetEnumerator()) {
  Write-Host "Downloading $($pair.Key) ..."
  Invoke-WebRequest -Uri $pair.Value -OutFile $pair.Key -UseBasicParsing -TimeoutSec 300
}

Write-Host "Done. Les visuels Active protection (isolated, encrypted, audit, permissions), CTA (bridge) et contact (whale) viennent des assets du design d'origine : les placer dans static\images\ si besoin."
