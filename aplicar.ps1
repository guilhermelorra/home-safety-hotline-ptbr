# Copies the translated files into the game. -Restaurar puts the English originals back.
param([switch]$Restaurar,
      [string]$Jogo = 'C:\Program Files (x86)\Steam\steamapps\common\Home Safety Hotline')
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$build = Join-Path $here 'build\Home Safety Hotline_Data'
$orig = Join-Path $here 'original\Home Safety Hotline_Data'
$data = Join-Path $Jogo 'Home Safety Hotline_Data'

if (Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.ProcessName -like 'Home Safety*' }) {
  Write-Host 'O jogo está aberto. Feche o jogo e rode de novo. Nada foi alterado.'; exit 1
}
if (-not (Test-Path $data)) { Write-Host "Não achei o jogo em: $Jogo"; exit 1 }

function Get-Sha($f) { (Get-FileHash -LiteralPath $f -Algorithm SHA256).Hash }
$files = @(Get-ChildItem $build -Recurse -File | ForEach-Object { $_.FullName.Substring($build.Length + 1) })
if (-not $files.Count) { Write-Host 'Pasta build vazia. Nada foi alterado.'; exit 1 }

# If a file is neither our original nor our translation, the game was updated: do not overwrite it.
$strange = @($files | Where-Object {
  $now = Get-Sha (Join-Path $data $_)
  $now -ne (Get-Sha (Join-Path $orig $_)) -and $now -ne (Get-Sha (Join-Path $build $_))
})
if ($strange.Count) {
  Write-Host 'Estes arquivos do jogo mudaram (atualização da Steam?). Nada foi alterado:'
  $strange; exit 1
}

$from = if ($Restaurar) { $orig } else { $build }
foreach ($f in $files) { Copy-Item -LiteralPath (Join-Path $from $f) -Destination (Join-Path $data $f) -Force }
$bad = @($files | Where-Object { (Get-Sha (Join-Path $data $_)) -ne (Get-Sha (Join-Path $from $_)) })
if ($bad.Count) { Write-Host 'FALHOU a conferência destes arquivos:'; $bad; exit 1 }
if ($Restaurar) { Write-Host "Pronto: jogo de volta ao inglês ($($files.Count) arquivos)." }
else { Write-Host "Pronto: tradução aplicada ($($files.Count) arquivos)." }
