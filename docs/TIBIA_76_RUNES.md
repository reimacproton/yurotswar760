# Tibia 7.6 — Runas

## Método e limites
- **Referência alvo:** Tibia 7.6 (2005-12-12).
- **Fontes acessadas:** `Updates/7.5` e `Updates/7.6` (Tibia Fandom API, wikitext) para contexto de sistema; `World War/data/spells/spells.xml` e `World War/data/spells/runes/*.lua` para evidência do projeto YurOTS/War.
- **Limitação:** sem acesso a tabela canônica 7.6 de runas (nome, magic level, level, mana, soul, charges, vocações, preço NPC, efeito). Não invento números.

## Contexto de sistema (histórico)
- **Confirmada (7.5, 2005-08-09):** Soul Points foram introduzidos para limitar rune-making; runas passaram a poder ser compradas de NPCs; runas não-ofensivas afetam automaticamente o usuário se houver mais de um personagem no field; não é possível conjurar magic fields em objetos impassáveis (`Updates/7.5`).
- **Confirmada (7.6, 2005-12-12):** custo de mana de spells aumentado com regen aumentada; instant spells em alguns casos mais baratas; requisito de nível substituiu requisito de magic level para spells (o texto diz "spells"; aplicação específica a runas não detalhada no wikitext obtido). Classificação da aplicação a runas: **Inferida/Não confirmada**.
- **Não confirmada:** quantidade de soul por runa, charges padrão na 7.6, reagentes (blank rune etc.) e regras exatas de rune-making.

## Runas presentes no projeto (YurOTS/War) — evidência local

Fonte: `World War/data/spells/spells.xml` (entradas `<rune ...>`). Campos no projeto: `id`, `charges`, `maglv`, `mana`, `enabled`. Não há `lvl`, `soul`, `vocations`, `words` de conjuração.

| Runa (name) | ID item (projeto) | charges (projeto) | maglv (projeto) | mana (projeto) | Classificação vs 7.6 |
|---|---:|---:|---:|---:|---|
| Light Magic Missile | 2287 | 5 | 0 | 0 | Não confirmada |
| Poison Field | 2285 | 3 | 0 | 0 | Não confirmada |
| Heavy Magic Missile | 2311 | 5 | 1 | 0 | Não confirmada |
| Fire Field | 2301 | 3 | 1 | 0 | Não confirmada |
| Intense Healing | 2265 | 1 | 1 | 0 | Não confirmada |
| Fireball | 2302 | 3 | 2 | 0 | Não confirmada |
| Energy Field | 2277 | 3 | 3 | 0 | Não confirmada |
| Antidote | 2266 | 1 | 0 | 0 | Não confirmada |
| Animate Dead | 2316 | 2 | 4 | 0 | Não confirmada |
| Envenom | 2292 | 3 | 4 | 0 | Não confirmada |
| Desintegrate | 2310 | 3 | 4 | 0 | Não confirmada |
| Poisonbomb | 2286 | 2 | 4 | 0 | Não confirmada |
| Great Fireball | 2304 | 2 | 4 | 0 | Não confirmada |
| Firebomb | 2305 | 2 | 5 | 0 | Não confirmada |
| Convince Creature | 2290 | 1 | 5 | 0 | Não confirmada |
| Poison Wall | 2289 | 4 | 5 | 0 | Não confirmada |
| Chameleon | 2291 | 1 | 4 | 0 | Não confirmada |
| Ultimate Healing | 2273 | 1 | 4 | 0 | Não confirmada |
| Explosion | 2313 | 3 | 6 | 0 | Não confirmada |
| Soulfire | 2308 | 2 | 7 | 0 | Não confirmada |
| Fire Wall | 2303 | 4 | 13 | 0 | Não confirmada |
| Magic Wall | 2293 | 4 | 9 | 0 | Não confirmada |
| Energy Bomb | 2262 | 2 | 10 | 0 | Não confirmada |
| Energy Wall | 2279 | 4 | 9 | 0 | Não confirmada |
| Sudden Death | 2268 | 1 | 15 | 0 | Não confirmada |
| Paralyze | 2278 | 1 | 18 | 0 | Não confirmada |

### Runas de monstro no projeto (não Tibia original)
`spells.xml` também define runas com IDs 5000+ (warlock/demon/dragonlord etc., `maglv=4000`, `mana=0`). **Classificação:** específico do projeto; não aplicável ao Tibia 7.6.

## Scripts de runa observados (projeto)
- `runes/light magic missile.lua`: ataque energy, projétil fire (`NM_ANI_FIRE` no script, nome pode ser enganoso), efeito explosão/energia, `minDmg=(level*2+maglv*2)*0.1`, `maxDmg=(level*2+maglv*2)*0.2`.
- `runes/sudden death.lua`: ataque physical, `NM_ANI_SUDDENDEATH`, `NM_ME_MORT_AREA`, `minDmg=(level*2+maglv*3)*1.2-30`, `maxDmg=(level*2+maglv*3)*1.6`.
- `runes/ultimate healing.lua`: cura (`ATTACK_NONE`, offensive=false), `minDmg=(level*2+maglv*3)*2.2` (floor 250), `maxDmg=(level*2+maglv*3)*3` (floor 250).
- **Classificação:** Observado no projeto YurOTS/War. Não confirmada equivalência com Tibia 7.6.

## O que faltou confirmar (7.6 original)
- Fórmulas oficiais/observadas de dano/cura das runas em 7.6.
- Requisitos de level (7.6 introduziu level requirement para spells), mana de conjuração, soul, vocações permitidas, palavras de conjuração.
- Se runas de suporte (ex.: Destroy Field, Chameleon, Animate Dead, Convince Creature) tinham comportamento idêntico ao observado no projeto.
