# Tibia 7.6 — Fórmulas (exp, combate, magia, regen, defesa)

## Método e limites
- **Fontes históricas acessadas:** `Updates/7.6` (mudança de regen/custo de mana) e `Updates/7.5` (soul points) via Tibia Fandom API.
- **Fonte moderna (NÃO usar como prova de 7.6):** `Formulae` do Tibia Fandom (API) foi obtida parcialmente; ela contém mecânicas modernas (Monk, Imbuing, Prey, bosstiary, fórmula de speed atual, notas "não corretas desde 2020" para dano de spell). **Classificação: Não aplicável como evidência direta de 7.6**.
- **Fonte de projeto (YurOTS/War):** `World War Source/devcpp/obj/player.cpp`, `spells.cpp` (trechos), `World War/config.lua`, `World War/data/spells/lib/spells.lua` e scripts de runas.
- **Regra:** números abaixo só quando observados no código do projeto ou explicitamente confirmados em fonte histórica. Fórmulas Tibia 7.6 originais permanecem majoritariamente **Não confirmadas**.

## Experiência (level)

### Tibia (geral/histórico)
- **Corroborada (fórmula clássica amplamente conhecida; presente na página moderna Formulae, mas fórmula de XP é historicamente estável):** página `Formulae` mostra `Exp total para level = 50*lvl^3/3 - 100*lvl^2 + 850*lvl/3 - 200` e `Exp para próximo nível = 50*lvl^2 - 150*lvl + 200`. **Classificação para 7.6:** Corroborada (fórmula histórica estável), mas não reconfirmada contra fonte primária 2005 neste ambiente.
- **Não confirmada:** eventuais diferenças específicas de 7.6 (não há indicação de mudança em 7.6).

### Projeto (YurOTS/War)
- `player.cpp`: `addExp()` soma experiência e sobe nível enquanto `experience >= getExpForLv(level+1)`; ao subir nível aplica ganhos de HP/mana/cap por vocação (`g_config.HP_GAIN/MANA_GAIN/CAP_GAIN`) e ajusta speed. (`player.cpp` ~1778-1799).
- `player.cpp`: `getExpForNextLevel()` retorna `getExpForLv(level + 1) - experience` (~2536).
- `preSave()` em morte (War): reseta posição para masterPos, ajusta `level` para o nível base por vocação, `experience = getExpForLv(level)` e reduz `healthmax/manamax` pelos ganhos por nível do motor; `capacity` é preservada (`player.cpp` ~1812-1852).
- **Não confirmada:** implementação interna de `getExpForLv()` (não localizada no trecho lido; pode estar em outro arquivo).

## HP / Mana / Capacity por level

### Tibia (fórmula moderna, não prova 7.6)
- Página `Formulae` lista ganhos por vocação (Knight/Paladin/Sorcerer/Druid) e totais. **Não confirmada para 7.6** (página moderna; mas valores de vocações clássicas costumam ser estáveis; sem fonte 2005 aqui).

### Projeto (YurOTS/War)
- `config.lua`: `capgain = {"10","10","10","20","25"}`, `managain = {"5","30","30","15","5"}`, `hpgain = {"5","5","5","10","15"}` para `{no-voc, sorcerer, druid, paladin, knight}`.
- `player.cpp`: constantes também existem no código (`HPGain`, `ManaGain`, `CapGain` e vetores gainHealth/gainMana). Ao morrer em War, `healthmax` e `manamax` são reduzidos por `g_config.HP_GAIN/MANA_GAIN * levelsLost`; `capacity` não é alterada para preservar inventário (`player.cpp` ~1836-1848).
- **Classificação:** Observado no projeto. Não confirmada igualdade com Tibia 7.6.

## Regeneração (HP/mana/soul)

### Tibia 7.6 original
- **Confirmada (7.6):** regeneração de mana foi aumentada (e custo de mana aumentado pelo mesmo fator). Sem números.
- **Confirmada (7.5):** soul points introduzidos para limitar rune-making. Sem taxa de regen de soul.
- **Não confirmada:** ticks/segundos, quantidade regenerada por tick, influência de vocation/promotion, regen de HP.

### Projeto (YurOTS/War)
- `config.lua`: `healthtickmul = 50`, `manatickmul = 90` (comentário: "how much faster do you recovery life,mana after eating food (1 - rl tibia)").
- `player.cpp`: `gainManaTicks`/vetores `gainManaVector` e `promotedGainManaVector` existem; lógica de tick usa vocação e item de anel (`ITEM_LIFE_RING_IN_USE`/`ITEM_RING_OF_HEALING_IN_USE`) para condições especiais (~1854-1878 trecho).
- Soul no projeto: `getStatusValue(PLAYERINFO_SOUL)` retorna fixo `100` (`player.cpp` ~1044). **Divergência provável** com Tibia (que tinha soul points desde 7.5).
- **Classificação:** Observado no projeto; não equivalente a Tibia 7.6.

## Magic level / mana gasta

### Projeto (YurOTS/War)
- `player.cpp`: `ManaMultiplier[5] = {1.0f, 1.1f, 1.1f, 1.4f, 3}` (no-voc/sorc/druid/paladin/knight) e `reqMana = 1600 * pow(ManaMultiplier[voc], maglevel)` com arredondamento para múltiplo de 20 (implementação observada no trecho: usa `400*pow(..., maglevel-1)` com arredondamento especial) (`player.cpp` ~1133-1145).
- Avanço de ML: ao gastar mana (`addManaSpent`), multiplica por `g_config.MANA_MUL[vocation]` se `YUR_MULTIPLIERS`, incrementa manaspent e sobe magic level quando atinge reqMana (`player.cpp` ~1756-1776).
- `config.lua`: `manamul = {"1","1","1","1","1"}`.
- **Classificação:** Observado no projeto. Não confirmada igualdade com Tibia 7.6.

## Dano/cura de magias (spells/runes)

### Tibia 7.6 original
- **Não confirmada:** fórmula de dano/cura em 7.6. A página moderna `Formulae` mostra fórmula base `floor(lvl*0.2) + (mlvl*x) + y` para spells e lista coeficientes, mas inclui aviso: "based upon observed values... no longer correct" após update 2020 e também contém conteúdo moderno. Não usar como 7.6.

### Projeto (YurOTS/War)
- Scripts de runa usam fórmula própria baseada em `level` e `maglv` (magic level), por exemplo:
  - LMM: `(level*2 + maglv*2)*0.1` a `(level*2 + maglv*2)*0.2` (`runes/light magic missile.lua`).
  - SD: `(level*2 + maglv*3)*1.2 - 30` a `(level*2 + maglv*3)*1.6` (`runes/sudden death.lua`).
  - UH: `(level*2 + maglv*3)*2.2` a `(level*2 + maglv*3)*3` (mínimo 250) (`runes/ultimate healing.lua`).
- **Classificação:** Observado no projeto. Não confirmada equivalência com Tibia 7.6.

## Melee (ataque/defesa)

### Tibia 7.6 original
- **Não confirmada:** fórmula de melee/skill/arma/defense em 7.6. Fórmulas modernas do Fandom (attack value/defense value com modos ofensivo/balanceado/defensivo) são modernas e não validadas para 7.6 aqui.

### Projeto (YurOTS/War)
- `player.cpp`: dano máximo de arma depende de skill, attack da arma e modo de luta (`modeAgress` 1/2/3). Ex.: `damagemax = mul*getSkill(SKILL_*,SKILL_LEVEL)*Item::items[...].attack/20 + Item::items[...].attack/10` com multiplicadores por modo; fists: `2*mul*getSkill(SKILL_FIST,SKILL_LEVEL) + 5` (~300-370).
- Defesa: soma skill de shield + defesa do item quando há shield; caso contrário defesa do item; modo afeta multiplicador (`modeDefens` 1/2/3) (~394-420).
- Armor: soma armor dos slots head/necklace/armor/legs/feet/ring (~374-392).
- **Classificação:** Observado no projeto. Não confirmada equivalência com Tibia 7.6.

## Distância

### Tibia 7.6 original
- **Confirmada (7.5):** spears quebram; small stones/throwing knives/throwing stars reutilizáveis (`Updates/7.5`).
- **Não confirmada:** fórmula de hit/chance/dano de distância em 7.6.

### Projeto (YurOTS/War)
- `config.lua`: `spearlosechance = 50`, `distmul = {"1","1","1","1","1"}`.
- `player.cpp`: dano de distância usa `getSkill(SKILL_DIST,SKILL_LEVEL)*Item::items[distitem->getID()].attack/20 + Item::items[distitem->getID()].attack/10` (trecho ~334).
- `config.lua`: `burstarrowdmg = {"1.0","5.0","0.34","0.55"}`.
- **Classificação:** Observado no projeto.

## Armor / redução de dano

### Tibia 7.6 original
- **Não confirmada:** fórmula de redução por armor/defense em 7.6.

### Projeto (YurOTS/War)
- Código de redução de dano por armor/defense não foi totalmente rastreado no trecho lido (`spells.cpp`/combate C++ não auditado por completo). **Não confirmada**.

## Wands/Rods (dano mágico por item)

### Tibia 7.6 original
- **Confirmada:** existem e consomem mana por tiro; mana conta para ML.
- **Não confirmada:** fórmula de dano, alcance e consumo por tipo.

### Projeto (YurOTS/War)
- `config.lua`: 5 tiers com `rodmana/wandmana` = 2/3/5/8/13 e ranges 4/3/2/1/3.
- **Classificação:** Observado no projeto.

## Resumo de confiança
- **Confirmado:** mudanças 7.6 de regen/custo de mana (relativas), introdução de level requirement para spells, wands/rods.
- **Corroborado:** estrutura geral de vocações clássicas e fórmula de XP estável.
- **Não confirmado:** quase todos os números/formulas exatas de 7.6 (dano, cura, regen em ticks, armor, distance hit chance, mana por spell).
