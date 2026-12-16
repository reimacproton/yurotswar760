# Instalação - YUROTS WAR 760

Este guia descreve uma instalação local básica do servidor a partir do repositório/pacote.

> **Importante:** o build do GitHub Actions e o runtime do servidor ainda precisam ser validados. Não assuma que um artefato publicado está funcional sem teste local.

## Pré-requisitos

- Windows compatível com executáveis 32/64 bits conforme pacote gerado (o workflow atual empacota para Windows x64).
- Cliente Tibia **7.6** para conectar ao servidor.
- Porta TCP configurada no servidor disponível (padrão no config: `7171`).

## Opção A — Usar artefato do GitHub Actions (quando disponível)

1. Acesse o repositório: https://github.com/reimacproton/yurotswar760
2. Abra a aba **Actions** e o workflow **build**.
3. Baixe o artefato `yurotswar760-windows-x64` (ZIP), se a execução tiver sido concluída e publicada.
4. Extraia o ZIP em uma pasta local (ex.: `C:\YurOTS-War760\`).

> O pacote público gerado pelo workflow remove a conta administrativa privada (`data/accounts/20.xml` e `data/players/Gamemaster.xml`).

## Opção B — Usar os arquivos do workspace/repositório local

Para teste local com os dados do repositório:
1. Copie/prepare uma pasta de runtime contendo:
   - `YurOTS.exe` (build local ou existente)
   - DLLs necessárias
   - `config.lua`
   - pasta `data/`
2. Garanta que `config.lua` aponte para `data/world/thais.otbm` (já configurado no repositório).

## Configuração mínima

Edite `config.lua` (ou `config.lua.example` copiado para `config.lua`) conforme seu ambiente:

- `ip = "127.0.0.1"` (ou IP da máquina/servidor)
- `port = "7171"`
- `servername`, `ownername`, `owneremail`, `location`, `url` (metadados)
- `worldname = "World War"`

Configurações já esperadas para este projeto (verificar antes de iniciar):
- `map = "data/world/thais.otbm"`
- `mapkind = "otbm"`
- `worldtype = "pvp-enforced"`
- `accmaker = "none"`
- `diepercent = {"10", "0", "0", "0", "0"}`

## Execução

1. Abra a pasta do runtime no Windows.
2. Execute `YurOTS.exe`.
3. Acompanhe o console/logs para erros de DLL, mapa, XML ou binding de porta.

Se o Windows bloquear DLLs/executável baixado da internet, desbloqueie os arquivos nas propriedades (quando aplicável) e tente novamente.

## Conexão (cliente Tibia 7.6)

- Endereço: IP configurado em `config.lua` (ex.: `127.0.0.1`)
- Porta: `7171` (ou a configurada)
- Contas de time (dados do repositório): `1/1` a `7/7` (Antica até Harmonia), conforme nomes exibidos na mensagem de login.

## Conta administrativa

O pacote público **não inclui** a conta administrativa privada. Para uso local, crie a conta admin manualmente após a instalação (veja [ADMINISTRATION.md](ADMINISTRATION.md)).

## Solução de problemas (básico)

- **Erro de DLL ausente:** confirme se as DLLs do pacote estão na mesma pasta do `YurOTS.exe`.
- **Falha ao carregar mapa/dados:** confirme caminhos `datadir` e `map` no `config.lua` e a presença da pasta `data/`.
- **Porta em uso:** altere `port` no `config.lua` ou libere a porta.
- **Cliente não conecta:** verifique IP/porta/firewall e se o servidor realmente iniciou.
- **Problemas de gameplay/morte/XP:** valide em runtime; o projeto ainda não tem validação de runtime documentada como concluída.
