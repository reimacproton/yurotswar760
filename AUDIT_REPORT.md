# Audit Report - YUROTS WAR 760

Data da auditoria/documentação: 2026-12-16  
Branch auditada: `main`  
Repositório: https://github.com/reimacproton/yurotswar760

## Escopo

Esta auditoria documenta o estado observado no workspace local para:
- estrutura do servidor e dados ativos;
- contas/personagens ativos;
- mapa/mundo (OTBM e XMLs);
- regras War no código/configuração;
- preparação de build/CI e testes estáticos;
- pendências de validação.

Não foram feitas alterações de código, XML, CMake, workflow ou testes nesta etapa de documentação.

## Evidências principais

### Repositório / workspace
- Repositório git com remote `origin` apontando para `https://github.com/reimacproton/yurotswar760.git`.
- Workspace com alterações locais pré-existentes (incluindo código-fonte, config, CMake, workflow e testes), conforme `git status` no momento da documentação.

### Contas e jogadores (dados ativos)
- Contas ativas em `World War/data/accounts/`: `1.xml` a `7.xml` e `20.xml` (8 arquivos).
- Contas 1–7 possuem 25 personagens cada (total 175).
- Conta `20.xml` possui apenas `Gamemaster`.
- `World War/data/players/Gamemaster.xml`: `account="20"`, `access="8"`.
- `World War/data/players` contém 176 arquivos XML ativos: 175 personagens dos times e `Gamemaster`. Os 23 arquivos órfãos/duplicados foram arquivados em `backup/` e não são carregados pelo servidor.

### Mapa e mundo
- `World War/data/world/thais.otbm` preservado:
  - tamanho: 796.594 bytes
  - SHA-256: `BD3EA20F477C61AA56FBD033D333CC40C66C83FB529A2AABF8C0D68CD64A58AA`
- Arquivos de mundo ativos neutralizados/vazios:
  - `map.xml` → `<spawns />`
  - `thais-spawn.xml` → `<spawns />`
  - `npc.xml` → `<npclist />` vazio
  - `raids.xml` → `<raids />`

### Configuração do servidor (`World War/config.lua`)
- `map = "data/world/thais.otbm"`
- `mapkind = "otbm"`
- `worldtype = "pvp-enforced"`
- `maxplayers = "250"`
- `accmaker = "none"`
- `freepremmy = "yes"`
- `diepercent = {"10", "0", "0", "0", "0"}`

**Nota técnica (importante):** `diepercent[1]` (EXP) está em `10` e não em `0`. Isso é intencional no estado atual porque `Player::getLostExperience()` (`player.h`) usa `DIE_PERCENT_EXP` para calcular a XP recebida pelo matador em PvP; zerar esse valor impediria XP por kill. Os demais percentuais permanecem `0` e o código War não aplica perda de itens/skills/ML.

### Regras War no código (`World War Source/devcpp/obj/player.cpp`)
- `Player::die()` contém comentário/implementação War: sem downgrade de ML/skill na morte.
- `Player::preSave()` (quando `health <= 0`): respawn em `masterPos` (templo/equipe), restaura HP/mana e reseta para nível base.
- Nível base por vocação no código:
  - voc 1/2 (Sorcerer/Druid): 60
  - voc 3/4 (Paladin/Knight): 80
  - fallback: 8 (ou valor menor atual em casos não mapeados) — inferência/segurança, não confirmada em runtime.
- `dropLoot()` ainda existe no código, mas a lógica War descrita acima evita o fluxo de perda típico no respawn tratado por `preSave()`.

### Build / CI / testes
- `CMakeLists.txt` presente (MinGW-w64 suportado; C++98; `WOLV_LOAD_NPC` omitido intencionalmente).
- `.github/workflows/build.yml` presente (Windows + MSYS2 MINGW64, build, stage, ZIP, artifact).
- Workflow remove `20.xml` e `Gamemaster.xml` do pacote público no estágio de empacotamento.
- Testes presentes:
  - `tests/validate_repo.py`
  - `tests/validate_war_rules.ps1`

## Achados

### Positivos
- OTBM de referência preservado (hash/tamanho conferidos).
- Mundo ativo sem spawns/NPCs/raids em XML.
- Conjunto de contas ativas reduzido ao esperado (7 times + admin).
- Existe base de CI e testes estáticos para invariantes.

### Riscos / pendências
1. **Build GitHub Actions não validado** neste ambiente (workflow criado, execução não confirmada).
2. **Runtime não validado** (boot do servidor, login das contas 1–7/20, PvP, morte, respawn no templo, XP por kill, ausência de perda de itens/skills/ML).
3. **Divergência histórica resolvida na documentação:** o requisito antigo citava "diepercent zerado", mas o estado real e os testes usam `{"10","0","0","0","0"}` para não bloquear XP por kill. Documentação e testes foram alinhados; o valor exato ainda requer validação em runtime.
4. **Higiene de `data/players` concluída:** 23 arquivos órfãos/duplicados foram arquivados; os testes confirmam 176 players ativos e nenhum órfão.
5. **Senha administrativa não é publicada**; documentação pública usa placeholder e procedimento local.

## Recomendações (sem execução neste passo)

- Validar o workflow `build` no GitHub Actions (push/dispatch) e confirmar artefato gerado.
- Executar teste de runtime em Windows:
  - boot do servidor;
  - login com contas de time;
  - morte em PvP (verificar XP por kill, sem perda de itens/skills/ML, respawn no templo da equipe);
  - login administrativo local (conta 20) e comandos básicos.
- Manter os arquivos arquivados em `backup/` como trilha de auditoria; não reintroduzir players órfãos no diretório ativo.
- Manter a credencial administrativa fora de documentos públicos e do pacote distribuído.
