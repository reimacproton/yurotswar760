# YUROTS WAR 760

[![Build](https://github.com/reimacproton/yurotswar760/actions/workflows/build.yml/badge.svg)](https://github.com/reimacproton/yurotswar760/actions/workflows/build.yml)

Servidor **YurOTS War 760** (protocolo Tibia 7.6 / base OpenTibia) preparado para um cenário de guerra PvP com 7 times, sem monstros/NPCs ativos no mundo e com regras de morte ajustadas para War.

> **Aviso importante:** este repositório contém o código-fonte e os dados do servidor. O **build no GitHub Actions** e a **validação de runtime** ainda precisam ser confirmados no ambiente de execução; este README não declara sucesso de build/runtime.

## Repositório oficial

- https://github.com/reimacproton/yurotswar760

## Visão geral

- **Motor/base:** YurOTS/OpenTibia (código legado C++98 no diretório `World War Source/`).
- **Modo de jogo:** War PvP (7 times: Antica, Nova, Secura, Amera, Calmera, Hiberna, Harmonia).
- **Mapa:** `World War/data/world/thais.otbm` preservado (sem alteração do OTBM).
- **Mundo ativo:** spawns de monstros, NPCs e raids neutralizados nos arquivos de mundo ativos.
- **Contas ativas:** apenas contas de time `1`–`7` e conta administrativa `20` (Gamemaster).
- **Sem afiliação com a CipSoft.**

## Estrutura do repositório

```text
.
├── .github/workflows/build.yml      # Workflow de build (Windows/MSYS2 MinGW-w64)
├── CMakeLists.txt                   # Build CMake (MinGW-w64 suportado)
├── World War/                       # Runtime/dados do servidor (config, data, DLLs históricas)
│   ├── config.lua
│   └── data/
│       ├── accounts/                # Contas XML ativas (1-7, 20)
│       ├── players/                 # Jogadores XML
│       └── world/                   # Mapa OTBM e XMLs de mundo
├── World War Source/                # Código-fonte C++ do servidor
├── docs/                            # Documentação
├── tests/                           # Validações estáticas (Python/PowerShell)
├── ACCOUNT_AUDIT.md
├── MAP_AUDIT.md
└── AUDIT_REPORT.md
```

## Estado atual (evidências do repositório)

- **Mapa preservado:** `World War/data/world/thais.otbm` (796.594 bytes), SHA-256 `BD3EA20F477C61AA56FBD033D333CC40C66C83FB529A2AABF8C0D68CD64A58AA`.
- **Mundo ativo neutralizado:** `map.xml` = `<spawns />`, `thais-spawn.xml` = `<spawns />`, `npc.xml` = `<npclist />` vazio, `raids.xml` = `<raids />`.
- **Contas ativas:** `1.xml` a `7.xml` (25 personagens cada) + `20.xml` (somente `Gamemaster`).
- **Conta administrativa:** `Gamemaster` (account 20, access 8).
- **Regra de morte War (código):** em `player.cpp`, `die()` não aplica downgrade de ML/skill; `preSave()` (quando `health <= 0`) faz respawn em `masterPos` (templo da equipe), restaura HP/mana, reseta para nível base e preserva itens/equipe. A função `dropLoot()` permanece no código, mas o fluxo de morte War não depende de perda de itens.
- **Níveis base por vocação (conforme código):** Sorcerer/Druid (voc 1/2) = 60; Paladin/Knight (voc 3/4) = 80; outras vocações = fallback para 8 (inferência/implementação de segurança, não confirmada por runtime).
- **Configuração de morte:** `config.lua` define `diepercent = {"10","0","0","0","0"}`. Motivo técnico: o cálculo de XP recebida pelo matador em PvP usa `DIE_PERCENT_EXP` (`Player::getLostExperience()`); zerar esse valor impede XP por kill. Os demais percentuais (mana/skill/equipamento/container) permanecem `0` e o código War não aplica perda de itens/skills/ML.
- **Build system:** `CMakeLists.txt` com toolchain suportada MinGW-w64 (legado C++98). `WOLV_LOAD_NPC` foi intencionalmente omitido (zero NPCs).
- **CI:** workflow `.github/workflows/build.yml` (Windows + MSYS2/MinGW64) compila, empacota ZIP e publica artefato.
- **Testes locais:** `tests/validate_repo.py` e `tests/validate_war_rules.ps1`.

## Instalação (pacote/ambiente local)

Consulte [docs/INSTALLATION.md](docs/INSTALLATION.md) para o passo a passo.

Resumo:
1. Obtenha o artefato/ZIP do build (quando disponível) ou compile localmente.
2. Extraia em uma pasta local.
3. Revise `config.lua` (porta, IP, nome do servidor, mensagem de login).
4. Execute o servidor (`YurOTS.exe`) em ambiente Windows compatível.
5. Conecte com cliente Tibia 7.6 apontando para o IP/porta configurados.

## Build

Consulte [docs/BUILD.md](docs/BUILD.md) para detalhes.

- Build local/CI usa **CMake + MinGW-w64 (MSYS2 MINGW64)**.
- O workflow do GitHub Actions gera o artefato `yurotswar760-windows-x64`.
- O pacote público remove a conta administrativa privada (`20.xml` / `Gamemaster.xml`) durante o empacotamento.

## Pesquisa histórica (Tibia 7.6)

A documentação histórica separa **Tibia original 7.6**, **implementação YurOTS** e **regras personalizadas War**, com classificação `Confirmada / Corroborada / Inferida / Não confirmada` e fontes/datas:

- [História e cronologia 7.4–8.0](docs/TIBIA_76_HISTORY.md)
- [Magias](docs/TIBIA_76_SPELLS.md) · [Runas](docs/TIBIA_76_RUNES.md) · [Itens](docs/TIBIA_76_ITEMS.md)
- [Fórmulas](docs/TIBIA_76_FORMULAS.md) · [Referências e limitações](docs/TIBIA_76_REFERENCES.md)

Nenhum valor numérico do Tibia 7.6 foi inventado; onde não houve fonte acessível, o documento registra `Não confirmada`.

## GitHub Actions

- Workflow: [build.yml](.github/workflows/build.yml)
- Badge: ![Build](https://github.com/reimacproton/yurotswar760/actions/workflows/build.yml/badge.svg)

O workflow foi criado no repositório, mas a execução bem-sucedida e a validade do artefato gerado dependem de validação no GitHub Actions/runtime.

## Administração

Consulte [docs/ADMINISTRATION.md](docs/ADMINISTRATION.md).

- Conta administrativa existente no repositório de desenvolvimento: **account 20 / Gamemaster / access 8**.
- O pacote público distribuído pelo workflow **não inclui** `20.xml` nem `Gamemaster.xml`.
- A senha administrativa **não é publicada** nesta documentação. Use um procedimento local privado para definir credenciais.

## Testes / validações

- `python tests/validate_repo.py` — valida invariantes estáticas do repositório (contas ativas, mapa, arquivos de mundo, hash do OTBM, marcadores de regra War).
- `powershell -ExecutionPolicy Bypass -File tests/validate_war_rules.ps1` — valida regras de contas/mundo.

Esses testes são validações estáticas; não substituem build real nem teste de runtime.

## Estado conhecido / limitações

- Build do GitHub Actions: **não validado neste ambiente**.
- Runtime do servidor (boot real, login, combate, morte/respawn): **não validado neste ambiente**.
- O cálculo exato de XP por kill em PvP depende do comportamento legado do motor e do valor `diepercent[1]`; a configuração foi mantida em `10` para não bloquear XP por kill, mas requer validação em runtime.
- `data/players` contém apenas os 176 jogadores ativos referenciados pelas contas 1–7 e 20 (175 de time + `Gamemaster`); órfãos/duplicados foram arquivados em `backup/`.

## Créditos

- Baseado no ecossistema **OpenTibia / YurOTS** e no código histórico do projeto YurOTS War 760.
- Créditos aos autores originais do OpenTibia/YurOTS e contribuidores do código legado (ver cabeçalhos de licença nos arquivos-fonte).

## Licença

Os arquivos-fonte C++ auditados contêm cabeçalho de licença **GNU General Public License v2 (ou posterior)** (OpenTibia). Consulte os cabeçalhos em `World War Source/` para os termos aplicáveis. Este repositório não declara afiliação com a CipSoft.
