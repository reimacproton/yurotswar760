# Build - YUROTS WAR 760

Este documento descreve como compilar o servidor a partir do código-fonte neste repositório.

> **Status:** o workflow de build existe no repositório, mas a execução bem-sucedida no GitHub Actions e a validação de runtime ainda precisam ser confirmadas.

## Visão geral do build

- Código-fonte principal: `World War Source/devcpp/obj/`
- Sistema de build: `CMakeLists.txt` (raiz)
- Alvo: `YurOTS` (executável Windows)
- Padrão C++: C++98 (legado)
- Toolchain suportada pelo projeto (conforme CMake): **MinGW-w64** (MSYS2)

## Dependências (MSYS2 / MINGW64)

O workflow instala os pacotes:
- `mingw-w64-x86_64-gcc`
- `mingw-w64-x86_64-cmake`
- `mingw-w64-x86_64-make`
- `mingw-w64-x86_64-zlib`
- `mingw-w64-x86_64-libxml2`
- `mingw-w64-x86_64-lua51`
- `mingw-w64-x86_64-boost`
- `mingw-w64-x86_64-pkgconf`
- `mingw-w64-x86_64-python`

Bibliotecas vinculadas no CMake (MinGW): Lua5.1, libxml2, zlib, wsock32, ws2_32, dbghelp. O cabeçalho `lua50_compat.h` adapta as chamadas Lua 5.0 usadas pelo motor legado à API Lua 5.1.

## Build local (MSYS2 MINGW64)

No shell **MSYS2 MINGW64**, na raiz do repositório:

```bash
cmake -S . -B build -G "MinGW Makefiles" -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --parallel
```

Saída esperada (não validada neste ambiente): `build/YurOTS.exe`.

## Observações sobre o CMake

- `WOLV_LOAD_NPC` é **intencionalmente omitido** (o projeto War não usa NPCs).
- Há bloco para MSVC, mas o código é legado C++98 e a toolchain documentada/suportada é MinGW-w64.
- As definições de compilação refletem recursos históricos do YurOTS habilitados no projeto.

## GitHub Actions (CI)

Workflow: `.github/workflows/build.yml`

Disparos configurados:
- `push` em `main`
- `pull_request` em `main`
- `workflow_dispatch` (manual)

Etapas principais:
1. Checkout
2. Setup MSYS2 (MINGW64) + dependências
3. Configure (`cmake -S . -B build ...`)
4. Build (`cmake --build ...`)
5. Verificação de `build/YurOTS.exe`
6. Stage do pacote
7. Criação do ZIP
8. Upload do artifact

### Empacotamento

O workflow monta `stage/yurotswar760-windows-x64/` com:
- `YurOTS.exe`
- DLLs do runtime/MSYS2 (quando encontradas)
- `config.lua.example` (cópia de `World War/config.lua`)
- `data/`
- `INSTALAR.md` e `README.md` (quando disponíveis)

Também remove do pacote público:
- `data/accounts/20.xml`
- `data/players/Gamemaster.xml`

## Validações estáticas (pré-build/runtime)

Na raiz do repositório:

```bash
python tests/validate_repo.py
```

```powershell
powershell -ExecutionPolicy Bypass -File tests/validate_war_rules.ps1
```

Esses testes ajudam a detectar regressões em invariantes (contas, mapa, XMLs de mundo, marcadores War), mas não substituem compilação nem execução real.

## Problemas comuns

- **CMake não encontra Lua/libxml2/zlib no MinGW:** confirme que está usando o shell `MINGW64` e os pacotes corretos.
- **Falha de link WinSock/dbghelp:** verifique toolchain MinGW-w64 e ambiente Windows.
- **Build passa mas runtime falha:** validar DLLs, `config.lua`, caminhos de `data/` e mapa OTBM.
