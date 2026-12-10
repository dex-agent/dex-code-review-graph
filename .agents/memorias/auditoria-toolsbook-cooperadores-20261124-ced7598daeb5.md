---
implementation_version: v2
layer: L2
slug: auditoria-toolsbook-cooperadores-20261124-ced7598daeb5
tags:
  - "#auto-memory/project"
---

# auditoria-toolsbook-cooperadores-20261124

Espelho da auto-memory do host ZCode (arquivo auditoria-toolsbook-cooperadores-20261124.md, tipo project).

Auditoria do TOOLSBOOK do CRG (2026-11-24): 11 → 20 fichas com 9 ferramentas externas em uso real (gate de notas, espelho/validador de memória, fiscal de fechamento, guarda-plaquinhas, estacionamento, motor de áudio, motor do toolsbook/reuso, finder do registry); check exit 0; 27 inspecionadas e 12 lacunas declaradas

Em 2026-11-24 o dono pediu repertório vivo: `$dex-find-tools` + `$dex-find-contexto-integrado` + `$ponytail full` + `$dex-localizar` + `$governancia-skills`, tabela de cooperadores (skills ricas, especialistas, mentores, oráculos, receitas/workflows) e auditoria do `TOOLSBOOK.json` conforme `dex.toolsbook.v2`.

**Resultado publicado (commit `f55e4ff2`, CI success):**
- 20 fichas (antes 11). As 9 novas: `gate-notas-citaveis`, `espelho-auto-memory`, `validador-memoria-lote`, `fiscal-fechamento`, `guarda-plaquinhas`, `estacionamento`, `motor-audio`, `toolsbook-motor`, `finder-registry-skills`.
- 27 itens em `inspected`, 12 em `unexplored`; `toolsbook.py --check` exit 0 (só warnings `external_sources_not_checked`, previstos no contrato); `--render` e `--index` regenerados.
- Gatilho `TOOLSBOOK-USO` no `AGENTS.md` já instalado e `INDEX.md` já apontava para os três artefatos — não duplicar.
- `tools/playbook/generate-playbook.py` e os dois `.agents/scripts/mcp-handshake*.mjs` ficaram **só inspecionados** (sem tríade/não executados), com hashes no catálogo.

**Como auditar (receita provada):**
1. `reuso.py "<intenção>" --repo . --skills --receipt --para <arquivo>` antes de escrever qualquer ficha; candidato do motor é pista, decisão é do LLM.
2. `toolsbook.py --schema`, `--card TOOLSBOOK.json <id>` e `--buscar` para ler fichas; `--facts` para hash de fonte local.
3. Ferramentas externas: `sources: {}` + `external_sources` com owner, localizador e sha256; registrar `evidence` com execução real (message_id, recibo, saída).
4. Projeções: `--index TOOLSBOOK.json > TOOLSBOOK.index.md`, `--render TOOLSBOOK.json > TOOLSBOOK.md`, depois `--check`.
5. Varredura de credencial antes do commit, sempre com controle positivo.

**Cooperadores com papel real neste bloco:** `dex-find-tools`, `dex-find-contexto-integrado`, `dex-localizador` + `ponytail full`, `governancia-skills`, `dex-toolsbook`, `entrevista-com-docs`, `interrogador-documental`, `investigador-socratico`, `chato`, `bruninha-agulha`, `questionador`, `critico-cetico`, `oraculo-solid` + `mentor-documental-clean-code`, `dex-notas-citaveis`, `consciencia-memorias`, `guarda-plaquinhas`, `estacionamento`, `dex-audio`/`dex-audio-motor`, `chama-o-vigia`. Receitas: global `~/.agents/workflow/INDEX.md` (39 pacotes `dex.workflow.v1`; `resolver-problemas-com-evidencia`, `manutencao-iterativa-com-evidencia`, `evolucao-de-ferramenta-reutilizavel`, `estudar-sessao-tropecos`) e local `workflow/INDEX.md` do CRG.

**Armadilhas pagas:** finder do registry usa AND — frase longa deu `matched=0`; reconsultar com termos menores (722 skills indexadas; `mentor-documental` 215, `oraculo` 128, `questionador` 38, `o-arquiteto` 22). `ponytail` não tem validador de evolução próprio; declarar lacuna, não forçar o validador do chato. Gates de `chato`, `critico-cetico`, `questionador`, `oraculo-solid` e `bruninha-agulha` com `valid=true`/`no_candidate`.

Relaciona: [[sonda-e-script-de-prova-seguem-dex-toolsbook]], [[fechamento-plaquinhas-e-garimpo-vivo-20261124]], [[regra-repetida-pelo-dono-vira-gate-nao-novo-id]], [[dex-audio-motor-contrato-novo-20261121]].

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^auditoria-toolsbook-cooperadores-20261124-ced7598daeb5-content
