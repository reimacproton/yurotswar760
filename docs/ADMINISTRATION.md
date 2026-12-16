# Administração - YUROTS WAR 760

Este documento descreve a administração local do servidor War 760 com foco em segurança operacional.

> **Importante:** não publique credenciais administrativas em repositórios públicos, issues, screenshots ou artefatos.

## Conta administrativa (estado do repositório de desenvolvimento)

No conjunto de dados do repositório/workspace existe uma conta administrativa para uso local:
- **Account:** `20`
- **Personagem:** `Gamemaster`
- **Access:** `8`

Evidências:
- `World War/data/accounts/20.xml` (conta 20 com personagem `Gamemaster`)
- `World War/data/players/Gamemaster.xml` (`account="20"`, `access="8"`)

A senha administrativa **não é documentada publicamente**. Se for necessário registrar localmente, use um placeholder como `<senha-privada>` em anotações privadas.

## Pacote público (GitHub Actions)

O workflow `.github/workflows/build.yml` remove do pacote público:
- `data/accounts/20.xml`
- `data/players/Gamemaster.xml`

Portanto, ao baixar o ZIP/artefato público, a conta administrativa privada **não estará incluída** por padrão.

## Como criar a conta administrativa local após baixar o pacote público

Faça isso apenas no seu ambiente local/privado.

### 1. Criar o arquivo da conta

Crie `data/accounts/20.xml` com a estrutura compatível com o loader XML do servidor:

```xml
<?xml version="1.0"?>
<account pass="<senha-privada>" type="1" premDays="999">
  <characters>
    <character name="Gamemaster" />
  </characters>
</account>
```

Substitua `<senha-privada>` por uma senha forte definida localmente.

### 2. Criar o arquivo do personagem

Crie `data/players/Gamemaster.xml` (ajuste posição/templo conforme sua necessidade local):

```xml
<?xml version="1.0"?>
<player name="Gamemaster" account="20" sex="1" lookdir="2" exp="0" voc="0" level="1" access="8" cap="400">
  <spawn x="32369" y="32241" z="7" />
  <temple x="32369" y="32241" z="7" />
  <skull type="0" kills="0" ticks="0" absolve="0" />
  <health now="150" max="150" food="0" />
  <mana now="0" max="0" spent="0" />
  <look type="75" head="0" body="0" legs="0" feet="0" />
  <skills>
    <skill skillid="0" level="10" tries="0" />
    <skill skillid="1" level="10" tries="0" />
    <skill skillid="2" level="10" tries="0" />
    <skill skillid="3" level="10" tries="0" />
    <skill skillid="4" level="10" tries="0" />
    <skill skillid="5" level="10" tries="0" />
    <skill skillid="6" level="10" tries="0" />
  </skills>
  <spells />
  <deaths />
  <inventory />
  <depots />
  <storage />
</player>
```

### 3. Proteger a credencial

- Não commitar a senha real.
- Não publicar `20.xml` com credencial real.
- Prefira manter a conta admin apenas no ambiente local de operação.
- Troque a senha local sempre que houver exposição acidental.

## Permissões e uso

- `access="8"` é o nível máximo observado na configuração de comandos do projeto (ex.: comandos sensíveis como `/shutdown` exigem access alto).
- Use a conta admin apenas para administração/testes locais.
- Evite usar a conta admin para gameplay normal de time.

## Validação recomendada (runtime)

Após criar a conta local:
- iniciar o servidor;
- testar login da conta `20` / personagem `Gamemaster`;
- validar comandos administrativos necessários;
- confirmar que a conta não interfere nos times 1–7.

> A validação de runtime não foi concluída neste ambiente de documentação.
