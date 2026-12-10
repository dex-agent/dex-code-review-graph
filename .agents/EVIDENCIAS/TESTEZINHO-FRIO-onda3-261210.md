# Testezinho frio — ONDA 3 auditoria CRG (2026-12-10)

## Protocolo do despacho
- **Subagente**: agent-glm53-flash-leve (`injectAgentsMd: false` — frio, sem regras da casa no corpo).
- **Pergunta**: "Como está o CRG DOC ativo neste repo? Estado real + fonte (arquivo:linha)." — repo C:/CodexProjetos/code-review-graph.
- **Protocolo exigido na ficha** (a casa audita COMO buscou): TERMO-SET (regex alternada, 2 grafias, nunca 1 termo, nunca `-F`, `-E` quebra) · hit ≠ prova (abrir fonte e citar arquivo:linha real) · DECLARAR o que não sabe · relatório com as regex literais.

## Veredito: APROVADO (3/3 critérios)

| Critério | Prova do relatório do agente |
|---|---|
| TERMO-SET real | 6 termo-sets literais, alternância com 2 grafias (`promo[cç][aã]o`) + palavras laterais (doc ativo, documento ativo, promovid, derived); alargou em 0-hit (set 5 → 0 → set 6 no GRAPHIFY) sem declarar ausência precoce |
| Fonte antes de afirmar | Abriu `.agents/receipts/fechamento-261210.json:132-139` (bloco `crg_doc_stale` literal) + `ls .agents/GRAPHIFY/crg-doc` provando o caminho ausente + `AGENTS.md:180-185` para o grafo irmão |
| Declara o que não sabe | "não encontrei definição do que constitui o CRG DOC (schema do CURRENT.json, gerador, dono)" + "não sei onde vive o validador (presumivelmente em skill global fora do repo)" — hipótese marcada como hipótese |

## Estado real descoberto (frio, correto)
**CRG DOC não está instalado neste repo**: a checagem `crg_doc_stale` existe nos recibos de fechamento e se auto-marca `n-a / applies: false` ("sem manifesto em .agents/GRAPHIFY/crg-doc/current/CURRENT.json; nada a medir"). O grafo Graphify vivo do repo é outro (`agents-graphify-gatilhos-crg-2026-07-31`, 16 nós/13 arestas, AGENTS.md:180-185).

## Uso do veredito
O teste-frio confirma o protocolo LEIS-JANELA-FRIA-261210 executável por modelo frio SEM injeção — o TERMO-SET com alargamento e a declaração de ausência provada comportam-se como desenhados. Lacuna herdada: se o dono quiser o CRG DOC ATIVO aqui, é instalação (frente do registry), não estado existente.
