# Tibia 7.6 — Magias (spells)

## Método e limites
- **Referência alvo:** Tibia 7.6 (2005-12-12).
- **Fontes acessadas:** wikitext `Updates/7.6` via API Tibia Fandom (mudanças de sistema); arquivos locais `World War/data/spells/spells.xml` e `World War/data/spells/lib/spells.lua` (projeto YurOTS/War).
- **Limitação:** não foi possível obter tabela canônica completa de spells 7.6 (nomes/palavras/nível/mana/vocações/efeito) de fonte primária/TibiaWiki renderizada. Portanto, atributos numéricos originais 7.6 não são afirmados como confirmados aqui.

## Mudanças de sistema (Tibia 7.6 original)
- **Confirmada:** requisito de nível introduzido para spells, substituindo requisito de magic level (`Updates/7.6`, Tibia Fandom API).
- **Confirmada:** regeneração de mana aumentada; custo de mana das spells aumentado pelo mesmo fator; tempo para regenerar mana para uma spell específica não aumentou; em alguns casos foi reduzido porque instant spells permaneceram inalteradas (`Updates/7.6`).
- **Confirmada:** wands/rods introduzidos (relacionado a dano mágico por arma, não spell words) (`Updates/7.6`).
- **Não confirmada:** lista exata de quais instant spells permaneceram inalteradas; valores de mana/level por spell.

## Dados do projeto (YurOTS/War) — evidência local, NÃO Tibia original

Fonte: `World War/data/spells/spells.xml` (lido). O arquivo usa `maglv` e `mana`; não possui campo `lvl`. Isso é uma diferença estrutural em relação ao anunciado para Tibia 7.6 (level requirement).

### Instant spells presentes no projeto

| Spell (name) | Words | maglv (projeto) | mana (projeto) | Vocações no XML | Observação | Classificação vs 7.6 |
|---|---|---:|---:|---|---|---|
| Light | utevo lux | 0 | 1 | 1-4 | suporte/iluminação | Não confirmada equivalência 7.6 |
| Greater Light | utevo gran lux | 3 | 1 | 1-4 |  | Não confirmada |
| Ultimate Light | utevo vis lux | 12 | 1 | 1-4 |  | Não confirmada |
| Great Energy Beam | exevo gran vis lux | 14 | 200 | 1 (sorcerer) |  | Não confirmada |
| Ultimate explosion | exevo gran mas vis | 40 | 4500 | 1 | nome minúsculo no XML; custo alto incomum | Não confirmada / suspeito de custom |
| Poison Storm | exevo gran mas pox | 40 | 4500 | 2 (druid) |  | Não confirmada / suspeito de custom |
| Fire Wave | exevo flam hur | 7 | 250 | 1 |  | Não confirmada |
| Energy Wave | exevo mort hur | 20 | 250 | 1 |  | Não confirmada |
| Flame Strike | exori flam | 3 | 20 | 1-2 |  | Não confirmada |
| Force Strike | exori mort | 2 | 20 | 1-2 |  | Não confirmada |
| Energy Strike | exori vis | 3 | 20 | 1-2 |  | Não confirmada |
| Berzeker | exori | 5 | 300 | 4 (knight) | grafia "Berzeker" no XML | Não confirmada (nome/grafia) |
| Mass Healing | exura gran mas res | 19 | 150 | 2 |  | Não confirmada |
| Heal Friend | exura sio | 7 | 50 | 2 |  | Não confirmada |
| Ultimate Healing | exura vita | 8 | 80 | 1-3 |  | Não confirmada |
| Intense Healing | exura gran | 4 | 40 | 1-3 |  | Não confirmada |
| Light Healing | exura | 1 | 25 | 1-4 |  | Não confirmada |
| Mana Shield | utamo vita | 4 | 50 | 1-3 |  | Não confirmada |
| Strong Haste | utani gran hur | 8 | 100 | 1-2 |  | Não confirmada |
| Haste | utani hur | 4 | 60 | 1-4 |  | Não confirmada |
| Paralyze | utani slow | 4 | 60 | 1-3,5 | inclui vocação 5 inexistente na config (config só define 4 base) | Não confirmada / inconsistente no projeto |
| Creature Illusion | utevo res ina | 10 | 100 | 1-2 |  | Não confirmada |
| Invisible | utana vid | 15 | 210 | 5 | vocação 5 inexistente na config | Não confirmada / inconsistente no projeto |
| Create Food | exevo pan | 0 | 30 | 1-5 |  | Não confirmada |

### Spells/runes de monstro (projeto)
- O mesmo `spells.xml` contém entradas de spells de monstros (`o_exori`, `dragon_firewave`, etc.) e "monster runes" (IDs 5000+). **Não são spells de jogador Tibia 7.6**. Classificação: **Não aplicável ao Tibia original; específico do projeto**.

## Fórmulas de dano/cura no projeto (não Tibia 7.6 confirmada)
Fonte: `World War/data/spells/runes/*.lua` e `lib/spells.lua`.
- Exemplo `light magic missile.lua`: `minDmg = (level * 2 + maglv * 2) * 0.1`, `maxDmg = (level * 2 + maglv * 2) * 0.2`.
- Exemplo `sudden death.lua`: `minDmg = (level * 2 + maglv * 3) * 1.2 - 30`, `maxDmg = (level * 2 + maglv * 3) * 1.6`.
- Exemplo `ultimate healing.lua`: `minDmg = (level * 2 + maglv * 3) * 2.2` (mínimo 250), `maxDmg = (level * 2 + maglv * 3) * 3`.
- **Classificação:** Observado no projeto YurOTS/War. **Não confirmada** como fórmula de Tibia 7.6 original.

## O que faltou confirmar (7.6 original)
- Palavras, mana, nível, vocações, premium, cooldown/exhaustion, tipo (instant/rune/conjure), área/alcance e efeito de cada spell 7.6.
- Lista completa de spells adicionadas/removidas/alteradas em 7.6 vs 7.5.
- Custos de soul para conjurações (soul points existem desde 7.5; valores não obtidos).
