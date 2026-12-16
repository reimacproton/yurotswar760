# ACCOUNT AUDIT — YUROTS WAR 760

Data: 2026-12-16 (auditoria/alterações locais, sem commit/push)
Branch: `main`
Escopo: `E:\Github\yurotswar760\World War\data\accounts` e `World War\data\players`

## Resumo executivo
- Contas ativas finais: **8** (somente times 1-7 + admin 20).
- Contas removidas do diretório ativo: **10** (todas antigas/não-time/admin duplicadas).
- Personagens dos 7 times preservados: **175/175** arquivos presentes.
- Personagem administrativo exclusivo criado: **Gamemaster** (conta 20), único.
- Nenhuma conta antiga permanece acessível no diretório ativo de contas.

## Contas ativas (estado final)
| Conta | Senha (XML) | Tipo | premDays | Personagens | Status |
|---|---:|---:|---:|---:|---|
| 1.xml | 1 | 0 | 0 | 25 | Time ANTICA (preservado) |
| 2.xml | 2 | 0 | 0 | 25 | Time NOVA (preservado) |
| 3.xml | 3 | 0 | 0 | 25 | Time SECURA (preservado) |
| 4.xml | 4 | 0 | 0 | 25 | Time AMERA (preservado) |
| 5.xml | 5 | 0 | 0 | 25 | Time CALMERA (preservado) |
| 6.xml | 6 | 0 | 0 | 25 | Time HIBERNA (preservado) |
| 7.xml | 7 | 0 | 0 | 25 | Time HARMONIA (preservado) |
| 20.xml | 20 | 1 | 999 | 1 (Gamemaster) | Admin exclusiva (criada) |

## Conta administrativa 20/20 (implementação)
- Arquivo: `World War/data/accounts/20.xml`
- Estrutura usada (compatível com loader XML real `ioaccountxml.cpp`): `<account pass="..." type="..." premDays="..."><characters><character name="..."/></characters></account>`
- Personagem: `World War/data/players/Gamemaster.xml`
- Campos relevantes do player (compatíveis com `ioplayerxml.cpp`): `name="Gamemaster" account="20" access="8" voc="0" level="1" sex="1"`.
- Privilégio: `access=8` (máximo observado no `commands.xml`, inclui `/shutdown access="8"`; cobre todos os comandos administrativos listados).
- Associação a times: **nenhuma** (conta/personagem separado; sem uso das contas 1-7).

## Contas removidas do diretório ativo (arquivadas)
As contas abaixo foram movidas para `backup/removed-active-20261216-054157/accounts-removed/` (originais também permanecem no backup completo `backup/original-20261216-054157/`).

| Conta | Tipo | Personagens observados | Motivo |
|---|---:|---|---|
| 8.xml | 1 | 20 templates (Sorcerer/Druid/Paladin/Knight 1-4) | Admin/template antiga, duplicada com 9.xml |
| 9.xml | 1 | 20 templates (Sorcerer/Druid/Paladin/Knight 1-4) | Admin/template antiga duplicada |
| 147741.xml | 1 | Logen Miles | Conta antiga não-time |
| 159357.xml | 1 | Xupy II, Xupy IV, God Xupy | Conta GM antiga |
| 174255.xml | 0 | Aragami | Conta antiga não-time |
| 604309.xml | 1 | Drazharm | Conta antiga não-time |
| 666123.xml | 1 | Irie D | Conta antiga não-time |
| 727888.xml | 1 | God Danger, Pker, Danger III, Danger IV, Ufuk Sahin, Ufuk Sahin II, Danger Sorc | Conta GM antiga |
| 890607.xml | 1 | Pavlo | Conta antiga não-time |
| 8985999.xml | 1 | Suzey II | Conta antiga não-time |

## Players arquivados (removidos do ativo)
Movidos para `backup/removed-active-20261216-054157/players-removed/`:
- GMs/admin antigos: Danger II/III/IV, Danger Sorc, Drazharm, God Danger, God Xupy, Irie D, Logen Miles, Pavlo, Pker, Suzey II, Ufuk Sahin II, Ufuk Sahin, Xupy II, Xupy IV, Aragami.
- Templates antigos (contas 8/9): Sorcerer/Druid/Paladin/Knight + 1-4 (20 arquivos).

## Validação realizada
- Parse XML OK: contas 1-7,20; Gamemaster; map.xml; thais-spawn.xml; npc.xml; raids.xml.
- `ACTIVE_ACCOUNTS=8` e somente `1.xml..7.xml,20.xml`.
- `TEAM_CHARS_TOTAL=175`, `MISSING_TEAM_PLAYER_FILES=0`.
- Confirmação de ausência no ativo para personagens antigos (amostra): Logen Miles, Xupy II, God Danger, Danger IV, Suzey II, Drazharm, Irie D, Pavlo, Aragami, Sorcerer1, Knight4 = False.

## Observações de segurança
- A senha `20/20` foi aplicada conforme solicitação para ambiente privado inicial.
- A credencial não deve ser publicada em logs/release notes públicas; recomenda-se alteração local após validação.
- As contas removidas permanecem preservadas apenas em backups locais.
