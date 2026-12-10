---
name: "code-review-graph playbook"
description: "Regras de decisao e procedimentos deste projeto - projecao gerada das fontes citadas. Nao editar a mao."
type: playbook
generated_by: "tools/playbook/generate-playbook.py"
authority: derived_projection
sources_revision: "sha256:baa6bea194cd9076d57012054937cc14f17262a56bd861b62ff875e578c63004"
sent_revision: "sha256:baa6bea194cd9076d57012054937cc14f17262a56bd861b62ff875e578c63004"
do_not_edit: true
---
# Playbook - code-review-graph

## Como usar este playbook

Projecao GERADA das regras de decisao deste repo; a decisao completa mora na fonte citada.
Extratos terminam em '...' quando truncados. Táticas promovidas incluem a ação integral na seção de procedimentos.
Regenerar apos editar fonte: `python -B tools/playbook/generate-playbook.py --repo . --write`.
Verificar frescor: `python -B tools/playbook/generate-playbook.py --repo . --check` (exit 0 limpo, exit 2 drift).
Ativar trava de commit: `git config core.hooksPath tools/playbook/hooks`.
Destinatario do projeto: `--check-sent` valida as fontes enviadas neste clone.

## Regras de decisao (plaquinhas)

### CLI: code-review-graph

- Localizador: `CRG-BUMP-CONSUMIDORES`
- Gatilho: o [check de frescor](.agents/GATILHOS-VIVOS.md#staleness-artefatos-derivados).
- Extrato: **GATE DE CONSUMIDORES NO BUMP** (localizador `CRG-BUMP-CONSUMIDORES`): toda
- Fonte: `AGENTS.md#L142-L174`
- Selo: `pb-cea2d42b`

### Leitura obrigatoria (bootstrap)

- Localizador: `PENDENTES-LEDGER`
- Gatilho: 5. `.agents/PENDENTES.md` — ledger de pendências append-only (schema `dex.pendencias.v2`; gatilho `PENDENTES-LEDGER`)
- Extrato: 1. `AGENTS.md`
- Rotas (nomes, na ordem):
  - `AGENTS.md`
  - `.agents/ACTIVE.md`
  - `.agents/HANDOFF.md`
  - `.agents/PLAN-TASKS/ACTIVE.md`
- Fonte: `AGENTS.md#L197-L205`
- Selo: `pb-f28bbef6`

## Runbook <-> Playbook (procedimentos)

- (napkin ausente nesta copia)

## Plano de execucao vigente

-> `.agents/PLAN-TASKS/ACTIVE.md (local)` - nao viaja no clone.

## Fontes e revisao

| caminho | sha256 | Enviado? |
| --- | --- | --- |
| `AGENTS.md` | `0c451eebf023c0614e5e2d5ed42d72b915049acde5bfe23bd7d51c518ac2a70e` | sim |
| `.agents/napkin.md` | `ae6fb07ce5c6a1910078deeac56ac749157c4803c7eb1e545a8389d628102ae3` | sim |
| `.agents/PLAN-TASKS/ACTIVE.md` | `d19ea86493c8c9f2ee275182f436427ea5f7c01d32897d7d9049b16f003e727d` | sim |

sha256 = conteudo com fim de linha normalizado (CRLF -> LF); so bate com `sha256sum` do arquivo se ele estiver em LF.

## Superficie enviada vs local

- O clone entrega: raiz commitada (fontes enviadas, PLAYBOOK.md, PLAYBOOK.index.json, tools/).
- Nao viajam: `.agents/` inteiro (napkin, trilhos, auditorias) - itens marcados (local).
- Para táticas promovidas, consulte o campo Como neste Playbook. Para extratos locais, consulte a fonte pelo localizador.

## Secoes nao decodificadas

- DEMANDAS — a palavra do dono não se perde (ponteiro da skill `dex-demandas`) -> `AGENTS.md#L4` (sem token de localizador)
- COMBINADOS — a palavra do dono não se perde (ponteiro da skill `dex-combinados`) -> `AGENTS.md#L33` (sem token de localizador)
- Quick Reference -> `AGENTS.md#L61` (sem token de localizador)
- Non-Interactive Shell Commands -> `AGENTS.md#L71` (sem token de localizador)
- Beads Issue Tracker -> `AGENTS.md#L96` (sem token de localizador)
- Session Completion -> `AGENTS.md#L115` (sem token de localizador)
- Graphify local -> `AGENTS.md#L175` (sem token de localizador)
- Continuidade local (leitura obrigatória antes de trabalho não trivial) -> `AGENTS.md#L190` (sem token de localizador)
- Toolsbook — consulta e registro de ferramentas -> `AGENTS.md#L206` (sem token de localizador)
- LEIS-JANELA-FRIA-261210 (espelhadas do AGENTS global — valem nesta bancada) -> `AGENTS.md#L228` (sem token de localizador)
