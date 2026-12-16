# Changelog

Registro objetivo das mudanças relevantes documentadas neste estado do repositório. Datas e validações de runtime/build externo não foram confirmadas neste ambiente.

## [Não lançado / estado atual do workspace]

### Adicionado
- `CMakeLists.txt` para build do servidor com CMake + MinGW-w64 (C++98, fontes em `World War Source/devcpp/obj`).
- Workflow do GitHub Actions: `.github/workflows/build.yml` (Windows, MSYS2 MINGW64, build + empacotamento + artefato ZIP).
- Testes de validação estática:
  - `tests/validate_repo.py`
  - `tests/validate_war_rules.ps1`
- Documentação de auditoria:
  - `ACCOUNT_AUDIT.md`
  - `MAP_AUDIT.md`
- Conta administrativa local `20` com personagem `Gamemaster` (access 8) no conjunto de dados do workspace.

### Alterado
- `World War Source/devcpp/obj/player.cpp`:
  - lógica de morte ajustada para War: `die()` sem downgrade de ML/skill;
  - `preSave()` (quando `health <= 0`) reposiciona no `masterPos` (templo da equipe), restaura HP/mana e reseta para nível base por vocação (Sorcerer/Druid 60, Paladin/Knight 80; fallback 8 para outros casos, inferência não confirmada em runtime).
- `World War/config.lua`:
  - configuração War com `diepercent = {"10","0","0","0","0"}` (EXP/PvP kill configurado em 10; mana/skill/equipamento/container em 0). O valor de EXP não é zerado para não bloquear XP por kill no cálculo legado (`Player::getLostExperience()`).
- Dados de mundo ativos:
  - `World War/data/world/map.xml` neutralizado para `<spawns />`.
  - `World War/data/world/raids.xml` neutralizado para `<raids />`.
  - `World War/data/world/thais-spawn.xml` mantido vazio (`<spawns />`).
  - `World War/data/world/npc.xml` mantido vazio (`<npclist />`).
- Contas ativas reduzidas para 1–7 + 20 (conforme auditoria).

### Removido / omitido do build
- Definição `WOLV_LOAD_NPC` omitida intencionalmente no CMake (projeto War sem NPCs).
- Remoção de contas/personagens antigos do diretório ativo (com preservação em backup local, conforme `ACCOUNT_AUDIT.md`).

### Preservado
- `World War/data/world/thais.otbm` preservado (hash SHA-256 `BD3EA20F477C61AA56FBD033D333CC40C66C83FB529A2AABF8C0D68CD64A58AA`, 796.594 bytes).

### Validação
- Validações estáticas adicionadas/atualizadas no repositório.
- **Pendente:** validação de build no GitHub Actions e validação de runtime (boot/login/combate/morte/respawn/XP por kill).
