# Tibia 7.6 — Contexto Histórico (referência 2005-12-12)

## Escopo e método
- **Data de referência solicitada:** 2005-12-12 (dia do update de Natal 2005 / cliente 7.6, conforme Tibia Fandom `Updates/7.6`).
- **Fontes acessadas neste ambiente (2026-12-16):** API MediaWiki de `tibia.fandom.com` para páginas de updates/fórmulas (conteúdo wikitext retornado via `api.php`), e arquivos locais do projeto `World War` (YurOTS/War). Tentativas de acesso direto a `tibia.fandom.com`/`tibiawiki.com.br` via HTML foram bloqueadas por Cloudflare; `websearch` retornou HTTP 402; Wayback `available` indicou snapshot 2007 para `tibia.com/news` mas o fetch do conteúdo não retornou payload útil neste ambiente.
- **Limitação central:** não foi possível consultar Tibia.com original (2005) nem páginas completas renderizadas do TibiaWiki/Fandom além do wikitext obtido por API. Portanto, detalhes não presentes no wikitext obtido ou nos arquivos locais ficam **Não confirmados**.

## Legenda de confiança
- **Confirmada:** presente em fonte primária/registro histórico diretamente citado (neste relatório: wikitext de update Tibia Fandom obtido por API, com data/versão explícita).
- **Corroborada:** consistente entre fonte histórica secundária obtida e/ou observada no código/dados do projeto (quando aplicável).
- **Inferida:** conclusão lógica a partir de evidências, sem afirmação explícita na fonte.
- **Não confirmada:** não foi possível validar com fonte acessível neste ambiente.

## Cronologia (7.4 → 8.0)

| Versão | Data (fonte) | Tipo/resumo (fonte) | Confiança |
|---|---|---|---|
| 7.4 | 2004-12-14 (`Updates/7.4`, Tibia Fandom API) | Christmas Update 2004; login queue, móveis/tapestries, skill bars, crystal coins, Djinns e novas criaturas, raids aleatórias. | Confirmada (data/título/resumo no wikitext) |
| 7.5 | 2005-08-09 (`Updates/7.5`, Tibia Fandom API) | Summer Update 2005; Tiquanda/Port Hope, Dark Cathedral, worms para fishing, **Soul Points** para limitar rune-making, furniture packages, anti-luring, spears quebram, small stones/throwing knives/stars reutilizáveis, não conjurar magic fields em objetos impassáveis, boats/pirâmides como protection zones, runes não-ofensivas afetam usuário se houver >1 char no field, rope spots não bloqueáveis, compra de runas em NPCs. | Confirmada |
| 7.6 | 2005-12-12 (`Updates/7.6`, Tibia Fandom API) | Christmas Update 2005; sprites de coastline/mountains melhorados; **wands e rods introduzidos** (armas mágicas para sorcerers/druids), **regeneração de mana aumentada**, **custo de mana das spells aumentado** (tempo para regenerar mana para uma spell específica não aumentou; em alguns casos reduzido pois instant spells permaneceram inalteradas), **requisito de nível introduzido para spells** (substituiu requisito de magic level), luzes coloridas, documentos mostram último editor/data, Deeper Banuta adicionada. | Confirmada |
| 7.61 | 2006-05-05 (`Updates/7.61`, Tibia Fandom API) | Minor; cliente separado para test server em preparação para 7.8. | Confirmada |
| 7.7 | 2006-05-17 (`Updates/7.7`, Tibia Fandom API) | Technical Update; opções de mensagens privadas/white list, senior tutors reportam statements, suporte DirectX 9.0/OpenGL, reporte de crash. | Confirmada |
| 7.72 | 2006-06-09 (`Updates/7.72`, Tibia Fandom API) | Patch; correções técnicas de automap/autowalk. | Confirmada |
| 7.8 | 2006-08-01 (`Updates/7.8`, Tibia Fandom API) | Summer Update 2006; Shattered Isles/Liberty Bay, loot ownership (10s), spawn blocking só no piso atual, **Stamina**, usar runas pela battle window, novo sistema de hotkeys (self/target/crosshair), transporte por boat/carpet por comando, addons de outfit, skinning/dusting, novas criaturas (Pirates/Quaras etc.). | Confirmada |
| 8.0 | (página obtida: `#REDIRECT [[Updates/8.00]]`) | Conteúdo não obtido no ambiente. | Não confirmada (redirect não resolvido) |

## Mudanças de 7.6 relevantes para gameplay (foco do pedido)

### Wands e Rods
- **Confirmada (Updates/7.6):** wands/rods introduzidos como armas mágicas para sorcerers e druids; atacam alvo à distância enquanto empunhados, consumindo mana por disparo; mana usada conta para progresso de magic level.
- **Não confirmada:** dano base por wand/rod, alcance exato por item, tabela de mana por tiro por item, níveis/vocações exatos de cada wand/rod na 7.6 original (o wikitext de `Wand`/`Rod` não foi utilizável via API no recorte obtido; páginas de item individuais não foram extraídas).
- **Observado no projeto (YurOTS/War, não é Tibia original):** `World War/config.lua` define `wandmana = {"2","3","5","8","13"}`, `rodmana = {"2","3","5","8","13"}`, `wandrange = {"4","3","2","1","3"}`, `rodrange = {"4","3","2","1","3"}`. Isso indica 5 tiers de wand/rod com mana/range configuráveis no servidor; **não comprova** valores reais de Tibia 7.6.

### Sistema de magia (spells/runes)
- **Confirmada (Updates/7.6):** requisito de nível introduzido para spells (substituiu requisito de magic level). Regeneração de mana aumentada; custo de mana de spells aumentado pelo mesmo fator (tempo para regenerar mana para uma spell específica não aumentou); em alguns casos foi reduzido porque instant spells permaneceram inalteradas.
- **Confirmada (Updates/7.5):** Soul Points introduzidos para limitar rune-making; compra de runas em NPCs; runas não-ofensivas afetam usuário se >1 personagem no field; não conjurar magic fields em objetos impassáveis.
- **Não confirmada:** valores numéricos exatos de mana/level de cada spell/rune na 7.6 original, tempos de regeneração (segundos/ticks), fórmula exata de dano/cura de spells em 7.6, custos de soul por runa. O site de fórmulas moderno (`Formulae` no Tibia Fandom) contém fórmulas atuais/observadas modernas (inclui vocações Monks, sistemas pós-7.6, nota de que fórmulas de spell foram alteradas após update 2020) e **não deve ser usado como prova de 7.6**.

### Vocações/promoção
- **Corroborada pelo projeto/local:** `config.lua` lista vocações base `sorcerer, druid, paladin, knight` e promoções `master sorcerer, elder druid, royal paladin, elite knight`; `freepremmy = yes` no servidor War.
- **Não confirmada (para 7.6 original):** detalhes de promoção/quest de promoção, custos, NPCs e restrições exatas de 7.6 (não obtidos de fonte primária neste ambiente). Tibia 7.6 era pré-monk; ausência de monk no projeto é consistente com era 7.6.

## Diferenças 7.4/7.5/7.6/7.61/7.7/7.72/7.8/8.0 (resumo baseado em fontes obtidas)

- **7.4 (2004):** qualidade de vida/login/economia social (fila, crystal coin, skill bars) + conteúdo (Djinns/raids). Não menciona wands/rods/soul/stamina.
- **7.5 (2005-08):** expansão Darama/Tiquanda + anti-cheat/gameplay (soul points, worms, anti-lure, rope spot, spears break, stackwalk, boats PZ). Base imediata pré-7.6.
- **7.6 (2005-12):** overhaul mágico (level req em spells, regen/custos mana ajustados, wands/rods) + gráficos/luzes/documentos.
- **7.61/7.7/7.72 (2006):** transição técnica/cliente/testes para 7.8.
- **7.8 (2006-08):** conteúdo grande (Shattered Isles) + sistemas (stamina, loot ownership, hotkeys, addons, skinning/dusting). **Não confundir com 7.6.**
- **8.0:** não confirmado (redirect).

## Comparação com dados do projeto (YurOTS/War) — somente onde lido

| Aspecto | Tibia 7.6 original (fonte) | Projeto `World War` (YurOTS/War) observado | Classificação |
|---|---|---|---|
| Vocações base | Não confirmado em detalhe; 7.6 pré-monk (inferência histórica comum, mas não primária aqui). | `sorcerer,druid,paladin,knight` (`config.lua`). | Corroborada (consistente com era 7.6) |
| Wands/rods existem | Confirmada (7.6). | Config tem `rodmana/rodrange/wandmana/wandrange` (5 tiers). | Corroborada |
| Regeneração/custo mana 7.6 | Confirmada mudança relativa (aumentou regen e custo). | `manatickmul = 90`, `healthtickmul = 50`, `exhausted = 1900`, `exhaustedheal = 1000` (`config.lua`). Valores absolutos não comparáveis sem fonte 7.6. | Não confirmada equivalência |
| Soul points | 7.5 introduziu soul points (Confirmada). | `PLAYERINFO_SOUL` retorna `100` fixo (`player.cpp:1044`). | Divergência provável (projeto War simplifica) |
| Requisito de spell por nível | 7.6 introduziu level req (Confirmada). | `spells.xml` usa `maglv` (magic level) e não mostra `lvl`; ex.: UH `maglv=8`, SD rune `maglv=15`. | Divergência provável / Não confirmada equivalência |
| Rune-making limitações | 7.5 soul points (Confirmada). | Não verificado no código lido; runas no `spells.xml` têm `mana="0"`. | Não confirmada |
| Perda em morte | Não confirmado para 7.6 aqui. | War: `diepercent = {"10","0","0","0","0"}` (10% exp PvP kill award; sem perda de item/skill/mana em morte) e `preSave()` reseta para temple mantendo itens/skills/ml (`player.cpp`, `config.lua`). | Divergência clara vs Tibia padrão (projeto War) |

## Lacunas
- Não foi possível obter patch notes oficiais Tibia.com de 2005-12-12 (Wayback não retornou conteúdo útil no ambiente).
- Não foi possível extrair tabelas completas de spells/runes/itens 7.6 do TibiaWiki/Fandom por bloqueio Cloudflare/redirects.
- Fórmulas modernas do Fandom não são evidência de 7.6.
