# ACCOUNT AUDIT — YUROTS WAR 760

Data: 2026-12-16 (auditoria/alterações locais, sem commit/push)  
Branch: `main`  
Escopo: `World War/data/accounts` e `World War/data/players`

> Credenciais foram omitidas deste relatório. Consulte os XMLs locais apenas em ambiente privado.

## Resumo executivo

- Contas ativas finais: **8** (somente times `1..7` + conta administrativa `20`).
- Contas antigas/não-time removidas do diretório ativo: **10**.
- Personagens dos 7 times preservados: **175/175** arquivos presentes.
- Personagens órfãos removidos do diretório ativo: **22**.
- Único personagem ativo com `access != 0`: **Gamemaster** (`access=8`).
- Estado final validado: nenhuma conta antiga acessível, nenhum player órfão ativo, nenhum GM antigo ativo.

## Contas ativas

| Conta | Time | Personagens | Status |
|---|---|---:|---|
| `1.xml` | Antica | 25 | Preservada |
| `2.xml` | Nova | 25 | Preservada |
| `3.xml` | Secura | 25 | Preservada |
| `4.xml` | Amera | 25 | Preservada |
| `5.xml` | Calmera | 25 | Preservada |
| `6.xml` | Hiberna | 25 | Preservada |
| `7.xml` | Harmonia | 25 | Preservada |
| `20.xml` | Administração privada | 1 | `Gamemaster` |

A associação de time foi confirmada pelos valores de `lookfeet` dos 175 personagens: cada time possui 25 personagens com o mesmo valor (63, 94, 50, 125, 114, 57, 118).

## Administração

- Arquivo da conta: `World War/data/accounts/20.xml`.
- Personagem: `World War/data/players/Gamemaster.xml`.
- Estrutura XML compatível com `ioaccountxml.cpp`: `<account pass="..." type="..." premDays="..."><characters><character name="..."/></characters></account>`.
- Privilégio: `access="8"` em `ioplayerxml.cpp`, compatível com o maior nível observado em `data/commands.xml` (`/shutdown access="8"`).
- `Gamemaster` não pertence a nenhum time.
- O pacote público remove `20.xml` e `Gamemaster.xml`; a conta privada deve ser criada localmente com `tools/create_private_admin.py`.

## Contas removidas do ativo

Movidas para `backup/removed-active-20261216-054157/accounts-removed/` (originais também em `backup/original-20261216-054157/`):

| Conta | Observação |
|---|---|
| `8.xml` | Conta antiga/template duplicada |
| `9.xml` | Conta antiga/template duplicada |
| `147741.xml` | Conta antiga não-time |
| `159357.xml` | Conta GM antiga |
| `174255.xml` | Conta antiga não-time |
| `604309.xml` | Conta antiga não-time |
| `666123.xml` | Conta antiga não-time |
| `727888.xml` | Conta GM antiga |
| `890607.xml` | Conta antiga não-time |
| `8985999.xml` | Conta antiga não-time |

## Players removidos do ativo

### Vinculados às contas removidas

Movidos para `backup/removed-active-20261216-054157/players-removed/`: GMs/admin antigos, templates das contas 8/9 e personagens das contas antigas listadas acima.

### Órfãos detectados e arquivados

Movidos para `backup/removed-active-20261216-054157/players-removed/` por não estarem listados nas contas `1..7` nem `20`:

`Deamon.xml`, `Distarus.xml`, `Erox.xml`, `Evu.xml`, `Guardian Alien.xml`, `Halfhigh.xml`, `Jacke-Ekblom.xml`, `Jane the pal.xml`, `Jetob The Knight.xml`, `Jynx.xml`, `Kopie von Carchii.xml`, `Kopie von Naraku.xml`, `Kopie von Paladin2.xml`, `Kuwuten.xml`, `Naraku.xml`, `Sir Baxter.xml`, `Sorrrrc.xml`, `Typhoonia.xml`, `Villo.xml`, `Wiejski Chlopak.xml`, `Wurzel.xml`, `Xamox.xml`, `zu.xml`.

## Validação

- Parse XML OK para contas `1..7`, `20`, `Gamemaster.xml` e arquivos de mundo alterados.
- `ACTIVE_ACCOUNTS=8`: somente `1.xml..7.xml` e `20.xml`.
- `TEAM_CHARS_TOTAL=175`, `MISSING_TEAM_PLAYER_FILES=0`.
- `ACTIVE_PLAYERS=176` (175 times + 1 Gamemaster).
- `ORPHAN_PLAYERS=0`.
- `NONZERO_ACCESS=1`: apenas `Gamemaster/8`.
- Scripts: `python tests/validate_repo.py` e `powershell -File tests/validate_war_rules.ps1` aprovados.
`n
## Preservação

- Nenhum arquivo foi excluído: contas e players removidos foram movidos para backup fora do diretório ativo.
- Os 7 times e seus dados XML (nomes, equipamentos, atributos, vocações, lookfeet, posições e progressão) foram preservados.



