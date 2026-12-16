# MAP AUDIT — YUROTS WAR 760

Data: 2026-12-16 (auditoria/alterações locais, sem commit/push)  
Branch: `main`  
Escopo: `World War/data/world`, carregamento de mapa/spawn/NPC no código-fonte

## Preservação absoluta do OTBM

- Arquivo: `World War/data/world/thais.otbm`.
- Tamanho: `796594` bytes.
- SHA256: `BD3EA20F477C61AA56FBD033D333CC40C66C83FB529A2AABF8C0D68CD64A58AA`.
- Hash/tamanho idênticos ao registrado antes das alterações (`backup/removed-active-20261216-054157/otbm-before.txt`).
- Nenhuma conversão, reimportação, redesenho, alteração de tiles, coordenadas, templos ou áreas de proteção foi realizada.

## Carregamento real (evidência de código)

- `World War/config.lua`: `mapkind = "otbm"` e `map = "data/world/thais.otbm"`.
- `iomapotbm.cpp`: lê `OTBM_ATTR_EXT_SPAWN_FILE` e monta `map->spawnfile` a partir do diretório do mapa.
- O binário `thais.otbm` contém a string `thais-spawn.xml` (referência externa de spawn).
- `otserv.cpp`: para `SPAWN_XML`, executa `SpawnManager::instance()->loadSpawnsXML(g_game.getSpawnFile())`.
- `thais-spawn.xml` permanece vazio: `<spawns />`.
- `map.xml` foi neutralizado de centenas de `<monster ...>` para `<spawns />`.
- `raids.xml` foi neutralizado de raid com `Orshabaal` para `<raids />`.
- `npc.xml` permanece vazio (`<npclist>` sem entradas).
- `WOLV_LOAD_NPC` foi removido de `Makefile.win` e do bloco de inicialização de NPCs em `otserv.cpp`; a compilação CMake também não define essa macro.
- Não foi encontrado sistema automático de raids carregado na inicialização; mesmo assim o arquivo ativo foi neutralizado.

## Estado final dos arquivos de mundo

| Arquivo | Ação | Estado final |
|---|---|---|
| `thais.otbm` | Nenhuma | Intacto |
| `thais-spawn.xml` | Nenhuma (já vazio) | `<spawns />` |
| `map.xml` | Neutralizado | `<spawns />` |
| `npc.xml` | Nenhuma (já vazio) | `<npclist>` vazio |
| `raids.xml` | Neutralizado | `<raids />` |
| `thais-house.xml` | Nenhuma | Preservado |

## Resultado exigido

- Spawns ativos de monstros em XML: **0**.
- Raids ativos com monstros: **0**.
- NPCs ativos/carregados: **0** (arquivo vazio + macro de carregamento removida).
- Definições genéricas de monstros/NPCs podem permanecer na engine; não são carregadas no modo War.

## Limitação

- A confirmação final em runtime depende da execução do servidor compilado. Neste ambiente não há compilador instalado e o GitHub Actions ainda precisa validar o build. A auditoria estática e os testes de arquivos ativos estão aprovados.
