$ErrorActionPreference = 'Stop'
$base = $PWD.Path
if (-not (Test-Path (Join-Path $base 'World War\data'))) { $base = Split-Path -Parent $base }
$world = Join-Path $base 'World War\data'

function Assert-True($condition, $message) {
    if (-not $condition) { throw $message }
}

$accounts = Get-ChildItem (Join-Path $world 'accounts') -Filter '*.xml' | Sort-Object { [int]([IO.Path]::GetFileNameWithoutExtension($_.Name)) } | ForEach-Object { $_.Name }
$expected = @(1..7 | ForEach-Object { "$_.xml" }) + @('20.xml')
$accounts = @($accounts)
Assert-True (($accounts -join ',') -eq ($expected -join ',')) "accounts mismatch: $($accounts -join ',')"

foreach ($n in 1..7) {
    [xml]$x = Get-Content -Raw -Encoding UTF8 (Join-Path $world "accounts\$n.xml")
    $chars = @($x.account.characters.character)
    Assert-True ($chars.Count -eq 25) "account $n character count $($chars.Count)"
    foreach ($c in $chars) {
        Assert-True (Test-Path (Join-Path $world "players\$($c.name).xml")) "missing player $($c.name)"
    }
}

[xml]$adm = Get-Content -Raw -Encoding UTF8 (Join-Path $world 'accounts\20.xml')
Assert-True (@($adm.account.characters.character).Count -eq 1) 'admin account must have exactly one character'
Assert-True ($adm.account.characters.character.name -eq 'Gamemaster') 'admin character must be Gamemaster'
[xml]$gm = Get-Content -Raw -Encoding UTF8 (Join-Path $world 'players\Gamemaster.xml')
Assert-True ($gm.player.account -eq '20') 'Gamemaster account != 20'
Assert-True ($gm.player.access -eq '8') 'Gamemaster access != 8'

$allowedPlayers = @{}
foreach ($n in 1..7) {
    [xml]$x = Get-Content -Raw -Encoding UTF8 (Join-Path $world "accounts\$n.xml")
    foreach ($c in @($x.account.characters.character)) { $allowedPlayers[$c.name] = $true }
}
$allowedPlayers['Gamemaster'] = $true
foreach ($p in Get-ChildItem (Join-Path $world 'players') -Filter '*.xml') {
    [xml]$x = Get-Content -Raw -Encoding UTF8 $p.FullName
    $name = $x.player.name
    $expectedFile = "$name.xml"
    Assert-True ($allowedPlayers.ContainsKey($name)) "orphan active player: $name"
    Assert-True ($p.Name -eq $expectedFile) "duplicate/misnamed active player file: $($p.Name)"
    if ($name -ne 'Gamemaster') {
        Assert-True ($x.player.access -eq '0') "unexpected privileged player: $name"
    }
}

foreach ($rel in @('world\map.xml','world\thais-spawn.xml','world\npc.xml','world\raids.xml')) {
    $text = (Get-Content -Raw -Encoding UTF8 (Join-Path $world $rel)).ToLowerInvariant()
    Assert-True (-not $text.Contains('<monster')) "$rel contains monster spawn"
    Assert-True (-not $text.Contains('<npc ')) "$rel contains npc entry"
    Assert-True (-not $text.Contains('<npc>')) "$rel contains npc entry"
}

Write-Output 'ALL WAR RULE CHECKS PASSED'
