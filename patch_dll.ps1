# Translates the fixed phrases inside Assembly-CSharp.dll (original/ -> build/). Never touches the game.
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$managed = Join-Path $here 'original\Home Safety Hotline_Data\Managed'
$outDir = Join-Path $here 'build\Home Safety Hotline_Data\Managed'
Add-Type -Path (Join-Path $here 'tools\cecil\pkg\lib\net40\Mono.Cecil.dll')

# Keyed by Type::Method, so IDs such as 'Day'+n+'Complete' (Steam achievements) are never touched.
$map = New-Object System.Collections.Hashtable ([System.StringComparer]::Ordinal)
function Add-Text($method, $en, $pt) { $map["$method|$en"] = $pt }

Add-Text 'AccuracyTextUpdate::Update' 'SCORE: ' 'PONTOS: '
Add-Text 'AccuracyTextUpdate::Update' 'ACCURACY: ' 'PRECISÃO: '
Add-Text 'CallWindowBehavior::UpdateCallerInfo' 'CURRENT CALLER: ' 'NA LINHA: '
Add-Text 'MainCanvasBehavior::UpdateCallerInfo' 'CURRENT CALLER: ' 'NA LINHA: '
Add-Text 'CheerMeterBehavior::UpdateMeterVisuals' ': CRITICAL' ': CRÍTICO'
Add-Text 'CheerMeterBehavior::.ctor' 'Cheer Levels' 'Alegria'
Add-Text 'EmailWindowBehavior::DisplayEmail' '<b>Subject Line: ' '<b>Assunto: '
Add-Text 'EmailWindowBehavior::DisplayEmail' "</b> `n`nFrom: " "</b> `n`nDe: "
Add-Text 'EmailWindowBehavior::DisplayEmail' 'No Message to Display.' 'Nenhuma mensagem para exibir.'
Add-Text 'EntryCanvasStandaloneBehavior::EmptyMonster' 'No Entry Selected.' 'Nenhuma ficha selecionada.'
Add-Text 'MainCanvasBehavior::EmptyMonster' 'No Entry Selected.' 'Nenhuma ficha selecionada.'
Add-Text 'EntryListingBehavior::ShowLockedInfo' 'ENTRY INACCESSIBLE' 'FICHA BLOQUEADA'
Add-Text 'SubmitWindowBehavior::PopulateDropdownList' 'ENTRY INACCESSIBLE' 'FICHA BLOQUEADA'
Add-Text 'EntryListingBehavior::ShowEntryInfo' ' | <b>NEW</b>' ' | <b>NOVO</b>'
Add-Text 'EntryUnlockController::IncreaseTier' 'PERMISSIONS HAVE BEEN UPDATED. NEW ENTRIES NOW AVAILABLE.' 'PERMISSÕES ATUALIZADAS. NOVAS FICHAS DISPONÍVEIS.'
Add-Text 'GenericErrorPopupBehavior::ExitButton' 'ERROR: Cannot perform that action.' 'ERRO: Não é possível realizar essa ação.'
Add-Text 'MainCanvasBehavior::NextCallButton' 'Day is ending. Please hold.' 'O dia está acabando. Aguarde.'
$days = @{ 'Arcade Mode'='Modo Arcade'; 'Monday'='Segunda'; 'Tuesday'='Terça'; 'Wednesday'='Quarta'; 'Thursday'='Quinta'
  'Friday'='Sexta'; 'Saturday'='Sábado'; 'Sunday'='Domingo'; '3 Days Until Christmas'='Faltam 3 Dias para o Natal'
  '2 Days Until Christmas'='Faltam 2 Dias para o Natal'; '1 Day Until Christmas'='Falta 1 Dia para o Natal'; 'Christmas Day'='Dia de Natal' }
foreach ($k in $days.Keys) { Add-Text 'MainCanvasBehavior::WriteDayString' $k $days[$k] }
Add-Text 'MainCanvasBehavior::NoCallerWindow' 'NO CURRENT CALLERS' 'NINGUÉM NA LINHA'
Add-Text 'ScorecardBehavior::PopulateList' 'Day ' 'Dia '
Add-Text '<SubmitRoutine>d__13::MoveNext' 'ERROR: INSUFFICIENT PERMISSIONS.' 'ERRO: PERMISSÕES INSUFICIENTES.'
Add-Text '<SubmitRoutine>d__13::MoveNext' 'INFO SUCCESSFULLY SENT TO CLIENT. GOOD JOB!' 'DADOS ENVIADOS AO CLIENTE. BOM TRABALHO!'

$resolver = New-Object Mono.Cecil.DefaultAssemblyResolver
$resolver.AddSearchDirectory($managed)
$rp = New-Object Mono.Cecil.ReaderParameters
$rp.AssemblyResolver = $resolver
$rp.InMemory = $true
$asm = [Mono.Cecil.AssemblyDefinition]::ReadAssembly((Join-Path $managed 'Assembly-CSharp.dll'), $rp)

$queue = New-Object System.Collections.Queue
foreach ($t in $asm.MainModule.Types) { $queue.Enqueue($t) }
$done = New-Object System.Collections.Hashtable ([System.StringComparer]::Ordinal)
$count = 0
while ($queue.Count) {
  $t = $queue.Dequeue()
  foreach ($n in $t.NestedTypes) { $queue.Enqueue($n) }
  foreach ($m in $t.Methods) {
    if (-not $m.HasBody) { continue }
    foreach ($i in $m.Body.Instructions) {
      if ($i.OpCode.Name -ne 'ldstr') { continue }
      $key = "$($t.Name)::$($m.Name)|$($i.Operand)"
      if ($map.ContainsKey($key)) { $i.Operand = [string]$map[$key]; $done[$key] = $true; $count++ }
    }
  }
}
$missing = @($map.Keys | Where-Object { -not $done.ContainsKey($_) })
if ($missing.Count) { $missing | ForEach-Object { "NOT FOUND: $_" }; throw 'Some phrases were not found; DLL not written.' }
New-Item -ItemType Directory -Force $outDir | Out-Null
$asm.Write((Join-Path $outDir 'Assembly-CSharp.dll'))
$asm.Dispose()
"DLL OK: $count phrases replaced ($($map.Count) keys)"
