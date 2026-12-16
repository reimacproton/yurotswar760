# Tibia 7.6 — Referências e limitações

## Fontes acessadas (com data de acesso)
Acesso realizado em **2026-12-16** (ambiente do agente).

### Tibia Fandom (API MediaWiki, wikitext)
Usadas para obter wikitext bruto via `https://tibia.fandom.com/api.php?action=query&titles=...&prop=revisions&rvprop=content&rvslots=main&format=json`.

1. `Updates/7.6` — revisões/wikitext (contém data 2005-12-12, summary, changelist, teasers). **Usado.**
2. `Updates/7.4`, `Updates/7.5`, `Updates/7.61`, `Updates/7.7`, `Updates/7.72`, `Updates/7.8` — wikitext. **Usado.**
3. `Updates/8.0` — redirect para `Updates/8.00` (não resolvido). **Acesso parcial.**
4. `Formulae` — wikitext parcial (muito grande; seção inicial/índice obtido). **Usado com cautela (conteúdo moderno).**
5. `Formula` — redirect para `Formulae`. **Acesso parcial.**
6. Páginas `Wand`, `Rod`, `Vial`, `Mana Fluid`, `Life Fluid`, `Spell` — retornaram redirects/mini-conteúdo não útil para 7.6. **Não útil.**
7. Páginas de poções (`Mana Potion`, `Strong Mana Potion`, `Great Mana Potion`, `Health Potion`, `Strong Health Potion`, `Great Health Potion`, `Great Spirit Potion`, `Ultimate Health Potion`) — acessíveis via API, mas não foram incorporadas como prova 7.6 detalhada por limitação de tempo/escopo e risco de misturar dados de eras. **Acesso parcial.**

### Wayback / Internet Archive
- `https://archive.org/wayback/available?url=http://www.tibia.com/news/?subtopic=latestnews&timestamp=20051213` retornou snapshot mais próximo `20070110040636` (2007). Tentativa de fetch do conteúdo não retornou payload útil no ambiente. **Não confirmado conteúdo 2005.**

### Tibia.com
- Não foi possível obter conteúdo de patch notes 2005 diretamente (sem websearch funcional; Wayback sem payload útil). **Não acessado com sucesso.**

### TibiaWiki (tibiawiki.com.br)
- Bloqueado por Cloudflare/anti-bot no fetch HTML neste ambiente. **Não acessado.**

### Fontes locais do projeto (evidência YurOTS/War)
- `World War/config.lua` (lido)
- `World War/data/spells/spells.xml` (lido)
- `World War/data/spells/lib/spells.lua` (lido)
- `World War/data/spells/runes/light magic missile.lua` (lido)
- `World War/data/spells/runes/sudden death.lua` (lido)
- `World War/data/spells/runes/ultimate healing.lua` (lido)
- `World War/data/items/items.xml` (lido; mínimo, não catálogo completo)
- `World War Source/devcpp/obj/player.cpp` (trechos lidos via grep)
- `World War Source/devcpp/obj/spells.cpp` (trechos lidos via grep)

## O que foi confirmado
- Datas/nomes/resumos de updates 7.4, 7.5, 7.6, 7.61, 7.7, 7.72, 7.8 conforme wikitext Tibia Fandom API.
- Mudanças centrais de 7.6: wands/rods, regen mana aumentada + custo mana aumentado (fator equivalente; instant spells às vezes mais baratas), requisito de nível para spells substituiu magic level, luzes coloridas, labels em documentos, Deeper Banuta, gráficos coastlines/mountains.
- Mudanças 7.5 relevantes: soul points, worms para fishing, spears quebram, runas compráveis em NPC, anti-lure, rope spots, etc.

## O que ficou inferido
- Que 7.6 é pré-monk e consistente com vocações clássicas (sorcerer/druid/paladin/knight) — inferência consistente com projeto e ausência de monk no material 7.6, mas não comprovada por citação primária aqui.
- Que "level requirement para spells" em 7.6 provavelmente se aplica também a runas — inferência do texto; não explicitado.

## O que ficou não confirmado
- Números exatos 7.6: mana/level/vocação de cada spell e runa, dano/cura/área/alcance/efeito, preços, charges, soul costs.
- Fórmulas exatas 7.6: dano mágico, cura, melee, distance, armor/defense, regen ticks, ML mana.
- Catálogo de itens 7.6 (atributos completos).
- Conteúdo oficial Tibia.com de 2005-12-12.
- Detalhes de 8.0 (redirect não resolvido).

## Limitações técnicas do ambiente
- `websearch` retornou HTTP 402.
- `webfetch` para Fandom/TibiaWiki bloqueado por Cloudflare (403/challenge).
- API MediaWiki do Fandom funcionou para alguns títulos, mas alguns retornaram redirect/conteúdo não útil.
- Wayback disponível não trouxe payload utilizável para a notícia de 2005.

## Recomendações para confirmação futura (fontes)
- Wayback Machine: snapshots de `tibia.com`/`tibia.com/news` entre 2005-12-12 e 2005-12-31.
- TibiaWiki BR (`tibiawiki.com.br`) páginas de versão 7.6/spells/runes/itens (acesso manual/navegador).
- OtLand/OTServ archives históricos (2004-2006) para discussões de fórmula 7.6/7.7.
- Repositórios de dados OT 7.6 (items.otb/dat/spells.xml) com procedência declarada.
- Cliente/arquivos oficiais 7.6 (se disponíveis legalmente) para extração de strings.
