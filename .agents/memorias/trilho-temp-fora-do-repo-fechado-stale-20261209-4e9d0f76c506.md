---
implementation_version: v2
layer: L2
slug: trilho-temp-fora-do-repo-fechado-stale-20261209-4e9d0f76c506
tags:
  - "#auto-memory/project"
---

# trilho-temp-fora-do-repo-fechado-stale-20261209

Espelho da auto-memory do host ZCode (arquivo trilho-temp-fora-do-repo-fechado-stale-20261209.md, tipo project).

Trilho 2026-11-23-fechamento-temp-fora-do-repo FECHADO por stale-descoberto (2026-12-09): implementação já viva na fonte (outras janelas 261202-07) — 3 checagens no scan-fechamento.py, 0053/0189 fechadas; fechado por re-execução de provas (36 testes + suíte 186+58 + A-07 viva); VACINA: a checagem exige --since além de --temp-root, senão n-a fail-closed

O trilho `2026-11-23-fechamento-temp-fora-do-repo` (**morava no REGISTRY** `~/.agents/skills/.agents/PLAN-TASKS/`, não no CRG) ficou RASCUNHO enquanto o trabalho já tinha sido pago por outras janelas (ondas 261202-07). Fechado em 2026-12-09 **sem escrever uma linha de código**, por re-execução de provas:

- **Implementação já viva em `dex-fechamento-projeto-atualizado/scripts/scan-fechamento.py`:** superfície 16 `check_temp_fora_do_repo` (l.1346, com `.agents/TEMP-DISPOSITION.json`), 17 `check_aprendizado_fresco` (l.1435), 18 `formato_fechamento` (recibo `dex.fechamento.closing.v1`). Issues 0053 e 0189 já **fechadas** por outras janelas; plaquinha global `TEMP-DO-WINDOWS-NAO-SE-FISCALIZA` documenta o desenho (Temp do sistema NÃO varrida por default; `--temp-root` explícito religa).
- **Provas re-executadas na data:** 36 testes das 3 checagens verdes; suíte inteira 186 passed + 58 subtests; A-07 viva no CRG — resíduo plantado em mktemp + `--temp-root <pasta> --since <ISO>` → `status: stale` com a cura na mensagem ("dar destino durável ou declarar em TEMP-DISPOSITION — nada é apagado pelo fiscal"); sem flags → `status: ok` honesto.

**VACINA do re-executador:** a checagem exige `--since` (janela do bloco) ALÉM de `--temp-root` — sem a janela ela fica `n-a` fail-closed e o teste "parece" não pegar (custou 1 rodada extra: a07-red.json n-a vs a07-red2.json stale). A incerteza do trilho virou decisão de implementação.

Emenda de fechamento gravada no trilho (checklist integralizado) + linha no INDEX do PLAN-TASKS do registry atualizada para concluído.

Relaciona: [[metodo-iniciar-especificar-identificar-20261209]], [[briefing-manha-relatorio-e-fila-demandas-20261209]].

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^trilho-temp-fora-do-repo-fechado-stale-20261209-4e9d0f76c506-content
