# Build Migration Plan - YUROTS WAR 760

## Objetivo

Documentar o plano de migração/modernização de build para o servidor YurOTS War 760, com base no estado atual do repositório, sem declarar sucesso de build ou runtime não validado.

## Estado atual (evidenciado)

### O que já existe
- `CMakeLists.txt` na raiz para compilar o alvo `YurOTS` (C++98) a partir de `World War Source/devcpp/obj`.
- Workflow CI em `.github/workflows/build.yml` para Windows (`windows-latest`) usando MSYS2/MinGW-w64 (`MINGW64`).
- Empacotamento de artefato ZIP (`yurotswar760-windows-x64.zip`) com binário, DLLs, `data/` e `config.lua.example`.
- O workflow remove `data/accounts/20.xml` e `data/players/Gamemaster.xml` do pacote público.

### Toolchain atual suportada (no CMake)
- **Suportada:** MinGW-w64 (MSYS2), target Windows.
- **MSVC:** caminho presente no CMake (flags/libs básicas), mas o próprio CMake declara MinGW-w64 como toolchain suportada para esse código legado C++98.

### Dependências observadas no build CI
- CMake + make (MinGW)
- GCC/G++ (MinGW-w64 x86_64)
- zlib
- libxml2
- Lua 5.1 (com `lua50_compat.h` para a API Lua 5.0 usada pelo motor)
- Boost (uso real: `boost::bind`; `boost::tokenizer` foi removido de `houses.cpp`)
- pkgconf (resolução de dependências via CMake) e Python (testes estáticos)

## Lacunas conhecidas (antes de declarar migração concluída)

1. **Validação de build no GitHub Actions pendente**
   - O workflow existe, mas não há evidência neste ambiente de execução bem-sucedida no GitHub.

2. **Validação de runtime pendente**
   - Sem confirmação de boot real, login, PvP, morte/respawn War, XP por kill e ausência de perda de itens/skills/ML.

3. **Portabilidade limitada**
   - O projeto está orientado a Windows/MinGW; não há evidência de build Linux/macOS validado.

4. **Divergência de expectativa histórica sobre `diepercent`**
   - Estado atual usa `diepercent = {"10","0","0","0","0"}` por motivo técnico (XP por kill PvP depende de `DIE_PERCENT_EXP`).
   - Qualquer migração futura deve preservar esse comportamento até validação de runtime confirmar regra desejada.

5. **Higiene de dados**
   - Players órfãos/duplicados foram arquivados; `data/players` contém apenas os 175 personagens dos times e `Gamemaster`.
   - Os testes estáticos verificam ausência de órfãos, nomes de arquivo corretos e `access=0` para todos os players exceto `Gamemaster`.

## Plano recomendado (fases)

### Fase 0 — Baseline (sem mudança funcional)
- Validar build local no MSYS2 MINGW64 conforme workflow.
- Executar testes estáticos:
  - `python tests/validate_repo.py`
  - `powershell -ExecutionPolicy Bypass -File tests/validate_war_rules.ps1`
- Registrar resultado (sucesso/falha/logs) sem alterar regras do jogo.

### Fase 1 — CI confiável
- Rodar workflow `build` no GitHub Actions (push/dispatch).
- Confirmar:
  - configuração CMake;
  - compilação do `YurOTS.exe`;
  - criação do ZIP;
  - publicação do artifact.
- Se falhar, corrigir apenas build/empacotamento (não regras de gameplay).

### Fase 2 — Smoke test de runtime (manual)
- Testar pacote gerado em Windows limpo/VM.
- Validar:
  - boot do servidor;
  - carregamento do mapa `thais.otbm`;
  - login contas 1–7 e admin local;
  - ausência de monstros/NPCs;
  - PvP e regra de morte War (respawn templo, sem perda de itens/skills/ML, XP por kill conforme esperado).
- Documentar resultados reais.

### Fase 3 — Endurecimento de build (opcional, após baseline)
- Fixar versões de dependências/ambiente no CI quando possível.
- Adicionar checksum do artefato.
- Separar claramente pacote "público" vs "admin local".
- Melhorar logs de etapa e retenção de artefatos.

### Fase 4 — Migração futura (somente se necessário)
- Avaliar CMake presets e matriz de compilação (ex.: MSVC) **após** baseline MinGW estável.
- Só iniciar portabilidade Linux depois de estabilizar runtime Windows (código legado usa APIs WinSock/Win32).

## Critérios de aceite (para considerar migração de build "ok")

- [ ] GitHub Actions `build` executado com sucesso em `main`.
- [ ] Artefato ZIP gerado e baixável.
- [ ] Pacote extraído executa em ambiente Windows alvo (smoke test).
- [ ] Regras War críticas validadas em runtime (incluindo XP por kill sem perdas indevidas).
- [ ] Documentação atualizada com evidências reais (logs/versão/data).

## Fora de escopo deste plano

- Reescrita do motor legado.
- Mudanças de gameplay além das já presentes.
- Publicação de credenciais administrativas.
- Declaração de sucesso sem validação de CI/runtime.
