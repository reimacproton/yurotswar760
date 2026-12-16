# MAP AUDIT — YUROTS WAR 760

Data: 2026-12-16 (auditoria/alterações locais, sem commit/push)
Branch: `main`
Escopo: `E:\Github\yurotswar760\World War\data\world` e referências de carregamento no código-fonte.

## Resumo executivo
- `thais.otbm` **preservado integralmente** (hash/tamanho idênticos antes/depois).
- `thais-spawn.xml` já estava vazio e permanece vazio.
- `npc.xml` já estava vazio e permanece vazio.
- `map.xml` continha centenas de spawns de monstros e foi neutralizado para `<spawns />` (backup preservado).
- `raids.xml` continha raid com spawn de monstro e foi neutralizado para `<raids />`.
- Resultado esperado em runtime para dados ativos: **0 monstros carregados por spawn/raid ativo** e **0 NPCs carregados**.

## OTBM (referência definitiva)
- Arquivo: `World War/data/world/thais.otbm`
- Tamanho: `796594` bytes
- SHA256: `BD3EA20F477C61AA56FBD033D333CC40C66C83FB529A2AABF8C0D68CD64A58AA`
- Verificação: hash/tamanho idênticos ao estado pré-alteração (`backup/removed-active-20261216-054157/otbm-before.txt`).
- Ação: **nenhuma modificação** (sem conversão, sem edição, sem substituição).

## Evidências de carregamento (código)
- `iomapotbm.cpp`: lê atributo OTBM `OTBM_ATTR_EXT_SPAWN_FILE` e define `map->spawnfile` para `<mapdir>/<spawnfile>`.
- O binário `thais.otbm` contém strings `thais-spawn.xml` e `thais-house.xml` (indício consistente com referência interna de arquivos externos).
- `otserv.cpp`: após carregar mapa OTBM, executa `SpawnManager::instance()->loadSpawnsXML(g_game.getSpawnFile())` quando o loader retorna `SPAWN_XML`.
- `world/npc.xml` existe vazio; não foi encontrada evidência de carregamento automático de NPCs na inicialização auditada (além de arquivos de dados), mas o arquivo ativo permanece sem NPCs.

## Arquivos de mundo auditados
| Arquivo | Estado antes | Ação | Estado final |
|---|---|---|---|
| `thais.otbm` | Mapa OTBM existente (referência do projeto) | Nenhuma | Intacto/preservado |
| `thais-spawn.xml` | `<spawns />` vazio | Nenhuma | Vazio |
| `npc.xml` | `<npclist />` vazio | Nenhuma | Vazio |
| `thais-house.xml` | Vazio/minimal | Nenhuma | Preservado |
| `map.xml` | Continha muitos `<monster ...>` (Dwarf/Dragon/Giant Spider etc.) | Neutralizado | `<spawns />` vazio |
| `raids.xml` | Continha raid "Orsh" com `<area monster="Orshabaal" ...>` | Neutralizado | `<raids />` vazio |

## Verificação de conteúdo (ativa)
- `map.xml`: sem `<monster`, sem `<npc` = **OK**
- `thais-spawn.xml`: sem `<monster`, sem `<npc` = **OK**
- `npc.xml`: sem `<npc` entries = **OK**
- `raids.xml`: sem `<monster`, sem `<npc` = **OK**

## Monstros/NPCs (resultado)
- Spawns de monstros ativos em XML de mundo: **0**.
- Definições de raid com monstro ativas: **0**.
- NPCs ativos: **0**.
- Observação: definições de monstros/NPCs podem ainda existir em pastas de dados/biblioteca, mas não há fonte ativa de spawn/NPC no mundo auditada; o requisito operacional é atendido no estado atual dos dados ativos.

## Limitações / pendências de validação em runtime
- Não foi executado boot real do servidor neste ambiente (sem compilar/executar aqui). A confirmação final de “zero monstros/NPCs no mundo” deve ser feita no carregamento real após build.
- O loader OTBM usa o spawnfile referenciado pelo próprio OTBM; por isso `thais-spawn.xml` foi mantido vazio (compatível e seguro) e `map.xml` foi neutralizado para evitar qualquer uso acidental.

## Backup
- Backup completo original: `backup/original-20261216-054157/`
- Arquivamento desta intervenção: `backup/removed-active-20261216-054157/` (inclui contas/players removidos do ativo e `otbm-before.txt`).
