# Gameplay War - YUROTS WAR 760

Este documento descreve as regras de gameplay War observadas no código e nos dados do repositório.

> **Status de validação:** regras abaixo foram confirmadas por evidência estática (código/config/XML). **Build GitHub Actions e runtime ainda precisam ser validados**.

## Resumo do modo War

- Servidor configurado como **PvP-enforced** (`worldtype = "pvp-enforced"` em `World War/config.lua`).
- Mundo baseado no mapa `World War/data/world/thais.otbm` (preservado).
- Mundo ativo sem monstros, NPCs e raids nos XMLs de mundo:
  - `map.xml` = `<spawns />`
  - `thais-spawn.xml` = `<spawns />`
  - `npc.xml` = `<npclist />` vazio
  - `raids.xml` = `<raids />`
- 7 times (contas 1–7), com 25 personagens por conta (175 personagens de time).
- Conta administrativa separada (20 / Gamemaster), não associada aos times.

## Times / contas

As contas ativas de time são:
- `1` = Antica
- `2` = Nova
- `3` = Secura
- `4` = Amera
- `5` = Calmera
- `6` = Hiberna
- `7` = Harmonia

Evidência: `World War/data/accounts/1.xml` ... `7.xml` e `loginmsg/motd` em `World War/config.lua`.

## Regras de morte (War)

### Evidência em código (`World War Source/devcpp/obj/player.cpp`)

- `Player::die()`:
  - comentário/implementação indica: **sem downgrade de ML/skill na morte**.
  - o reset/respawn é tratado em `preSave()` (modo War).
- `Player::preSave()` quando `health <= 0`:
  - restaura `health` e `mana` para o máximo;
  - reposiciona o jogador para `masterPos` (`pos = masterPos`) — interpretado como templo/posição mestre da equipe;
  - preserva itens/equipamentos e associação de equipe (lógica de War no código/comentário);
  - reseta para nível base por vocação (nunca aumenta o nível);
  - ajusta `healthmax`/`manamax` usando os ganhos por nível do próprio motor, em vez de inventar valores absolutos;
  - preserva `capacity` para não impedir o uso dos itens mantidos;
  - preserva magic level/skills/spells/itens/equipe (comentário no código).

### Níveis base no respawn (conforme código)

- Vocações 1/2 (Sorcerer/Druid): **nível 60**
- Vocações 3/4 (Paladin/Knight): **nível 80**
- Outras vocações: **fallback para 8** (ou menor valor atual em caso não mapeado) — implementação de segurança/inferência, **não confirmada em runtime**.

### Loot / itens

- O código contém `Player::dropLoot()`, mas o fluxo War em `die()/preSave()` foi ajustado para evitar perda de itens/skills/ML no respawn.
- A não queda de itens deve ser confirmada em teste de runtime (PvP real).

## Configuração de morte (`diepercent`)

Estado atual em `World War/config.lua`:

```lua
diepercent = {"10", "0", "0", "0", "0"}
```

Interpretação técnica (evidência no código):
- O 1º valor (`DIE_PERCENT_EXP`) é usado por `Player::getLostExperience()` em `player.h` para calcular a XP recebida pelo matador em PvP.
- **Não está zerado** para não impedir XP por kill.
- Os demais percentuais permanecem `0`:
  - mana
  - skill
  - equipamento
  - container/backpack

Observação: o comportamento final (quanto XP é concedido em kill, e se há perdas indesejadas) depende do motor legado e deve ser validado em runtime.

## Outras configurações relevantes (config.lua)

- `maxplayers = "250"`
- `accmaker = "none"`
- `freepremmy = "yes"`
- `learnspells = "no"`
- `summonsallvoc = "no"`
- `maxsummons = 1`
- `pzlocked = 10*1000` (10s)

## O que ainda precisa de validação em runtime

- Login das contas 1–7 e admin local.
- Combate PvP entre times.
- Morte em PvP concede XP ao matador (com `diepercent[1]=10`).
- Ao morrer, jogador:
  - não perde itens;
  - não perde skills;
  - não perde magic level;
  - retorna ao templo/posição de equipe (`masterPos`);
  - reseta para nível base esperado.
- Ausência de monstros/NPCs no mapa carregado.
