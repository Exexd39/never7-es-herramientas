# Reemplaza archivos dentro de una ISO de PSP (ISO9660) en el sitio, sin Python.
# Solo escribe si el archivo nuevo cabe en el hueco del original (si no, avisa y no toca nada).
# Haz una copia de la ISO antes de usarlo.
# Uso (PowerShell):
#   .\iso_patch.ps1 -Iso "Never7_ES_prueba.iso" -IsoPath "/PSP_GAME/USRDIR/mac.afs" -Local "mac.afs"
param(
  [Parameter(Mandatory)] [string]$Iso,
  [Parameter(Mandatory)] [string]$IsoPath,
  [Parameter(Mandatory)] [string]$Local
)
$ErrorActionPreference = 'Stop'
$S = 2048
$Iso = (Resolve-Path $Iso).Path; $Local = (Resolve-Path $Local).Path
$fs = [System.IO.File]::Open($Iso, 'Open', 'ReadWrite')
try {
  function Read-At([long]$off, [int]$len) {
    $buf = New-Object byte[] $len; $fs.Seek($off, 'Begin') | Out-Null
    $n = 0; while ($n -lt $len) { $r = $fs.Read($buf, $n, $len - $n); if ($r -le 0) { break }; $n += $r }
    return ,$buf
  }
  $pvd = Read-At (16 * $S) $S
  if ([System.Text.Encoding]::ASCII.GetString($pvd, 1, 5) -ne 'CD001') { throw 'No parece una ISO9660' }
  $entries = New-Object System.Collections.ArrayList
  function Walk([long]$lba, [long]$size, [string]$path) {
    $data = Read-At ($lba * $S) $size; $i = 0
    while ($i -lt $data.Length) {
      $l = $data[$i]
      if ($l -eq 0) { $i = ([math]::Floor($i / $S) + 1) * $S; continue }
      $ext = [BitConverter]::ToUInt32($data, $i + 2); $ln = [BitConverter]::ToUInt32($data, $i + 10)
      $fl = $data[$i + 25]; $nl = $data[$i + 32]
      if (-not ($nl -eq 1 -and ($data[$i + 33] -le 1))) {
        $name = [System.Text.Encoding]::ASCII.GetString($data, $i + 33, $nl).Split(';')[0]
        $p = "$path/$name"
        [void]$entries.Add([pscustomobject]@{ Path = $p; Ext = [long]$ext; Len = [long]$ln; Rec = [long]($lba * $S + $i) })
        if ($fl -band 2) { Walk $ext $ln $p }
      }
      $i += $l
    }
  }
  Walk ([BitConverter]::ToUInt32($pvd, 158)) ([BitConverter]::ToUInt32($pvd, 166)) ''
  $e = $entries | Where-Object { $_.Path -ieq $IsoPath } | Select-Object -First 1
  if (-not $e) { throw "No existe $IsoPath en la ISO" }
  $data = [System.IO.File]::ReadAllBytes($Local)
  $starts = $entries | Where-Object { $_.Len -gt 0 -and $_.Ext -gt $e.Ext } | ForEach-Object { $_.Ext } | Sort-Object
  $next = if ($starts) { $starts[0] } else { $e.Ext + [math]::Ceiling($e.Len / $S) }
  $room = ($next - $e.Ext) * $S
  if ($data.Length -gt $room) { throw "El archivo nuevo ($($data.Length) bytes) no cabe en el hueco ($room bytes). Usa iso_patch.py." }
  $fs.Seek($e.Ext * $S, 'Begin') | Out-Null; $fs.Write($data, 0, $data.Length)
  $pad = (-$data.Length) % $S; if ($pad -lt 0) { $pad += $S }
  if ($pad) { $z = New-Object byte[] $pad; $fs.Write($z, 0, $pad) }
  $le = [BitConverter]::GetBytes([uint32]$data.Length); $be = $le.Clone(); [array]::Reverse($be)
  $fs.Seek($e.Rec + 10, 'Begin') | Out-Null; $fs.Write($le, 0, 4); $fs.Write($be, 0, 4)
  Write-Host "$IsoPath : $($e.Len) -> $($data.Length) bytes (en el sitio, LBA $($e.Ext))"
} finally { $fs.Close() }
