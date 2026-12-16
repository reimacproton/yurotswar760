# Tibia 7.6 — Itens (poções, vials, equipamentos, mídia/consumíveis)

## Método e limites
- **Fontes acessadas:** `Updates/7.6/7.5/7.4/7.8` (Tibia Fandom API wikitext) para contexto; páginas de poções/fluidos no Fandom foram consultadas via API mas o conteúdo útil para 7.6 (valores exatos de cura/mana, pesos, preços de época) não foi extraído de forma completa/primária; `World War/data/items/items.xml` e `config.lua` para evidência do projeto.
- **Limitação crítica:** `World War/data/items/items.xml` no repositório é um arquivo muito pequeno (3149 bytes, cabeçalho "Items for OTHire 0.0.1" com poucos itens como bag/gold coin) — **não é um catálogo completo de itens 7.6**. Portanto, comparação item-a-item com 7.6 é limitada.
- **Regra:** não inventar números.

## Poções e fluidos

### Contexto histórico
- **Confirmada (7.5):** worms passaram a ser necessários para fishing (consumível de pesca) (`Updates/7.5`).
- **Não confirmada:** stats exatos de mana potion/life fluid/health potion em 7.6 (cura/mana, preço NPC, peso, requisito). A existência de "vials" e fluidos é parte histórica do Tibia antigo, mas números específicos não foram validados por fonte primária acessível aqui.

### Evidência do projeto (YurOTS/War)
- `items.xml` atual **não contém** definições de vial/mana fluid/life fluid/potions (busca por nomes não retornou resultados). Isso indica que o inventário de itens do datapack lido é incompleto/minimal.
- `config.lua` não define efeitos de poções; define apenas parâmetros de combate/regen/itens de distância (`spearlosechance = 50`).
- **Classificação:** Não confirmada presença/ausência real no servidor em runtime; apenas ausência no `items.xml` lido.

## Wands e Rods
- **Confirmada (7.6):** wands e rods introduzidos para sorcerers/druids, consomem mana por tiro e contam para ML (`Updates/7.6`).
- **Não confirmada:** nomes, dano, alcance, mana por tiro, nível mínimo e preço de cada wand/rod na 7.6 original.
- **Projeto (YurOTS/War):** `config.lua` tem 5 tiers configurados:
  - `rodmana = {"2","3","5","8","13"}` (snakebite, moonlight, volcanic, quagmire, tempest — nomes no comentário do config)
  - `wandmana = {"2","3","5","8","13"}` (vortex, dragonbreath, plague, cosmic energy, inferno)
  - `rodrange = {"4","3","2","1","3"}`
  - `wandrange = {"4","3","2","1","3"}`
- **Classificação:** Nomes/mana/range acima são **observados no projeto**. Não confirmada correspondência exata com Tibia 7.6 original.

## Munição / armas de distância
- **Confirmada (7.5):** spears "break" em vez de ficar no chão; small stones, throwing knives e throwing stars podem ser reutilizados múltiplas vezes (`Updates/7.5`).
- **Projeto:** `spearlosechance = 50` em `config.lua` (chance de perder spear ao atirar). `burstarrowdmg = {"1.0","5.0","0.34","0.55"}`.
- **Classificação:** mudança 7.5 confirmada; parâmetros do projeto são configuração de servidor, não prova de 7.6.

## Itens/decoração/casas
- **Confirmada (7.4):** novos móveis/tapestries; crystal coins.
- **Confirmada (7.5):** furniture packages vendidos por NPCs; andar sobre objetos empilhados maiores (parcels/crates/chairs).
- **Confirmada (7.6):** documentos graváveis mostram último editor e data.
- **Projeto:** `houseitems.xml` tem 36 bytes (praticamente vazio). Não comparável.

## Equipamentos/armas
- **Não confirmada:** lista de equipamentos/armas 7.6, atributos (atk/def/arm/slots/peso). O `items.xml` do projeto é mínimo e não serve como base de comparação.
- **Não confirmada:** quais itens foram adicionados especificamente em 7.6 além de wands/rods (o wikitext de 7.6 só destaca wands/rods na seção de itens).

## Mídia/consumíveis relevantes
- **Confirmada (7.5):** worms para fishing.
- **Não confirmada:** food regeneration values, tipos de comida e tempos em 7.6. Projeto tem `healthtickmul = 50` e `manatickmul = 90` (multiplicadores de regen após comer), mas isso não descreve itens de comida.

## Lacunas
- Falta catálogo 7.6 de itens com IDs/atributos (items.otb/dat/spells.xml completo de era 7.6 ou fonte primária).
- Falta confirmação de preços/efeitos de potions/vials no período 7.6.
