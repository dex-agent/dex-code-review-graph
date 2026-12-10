---
implementation_version: v2
layer: L2
slug: dex-ppirtv-0060-cura-porteira-pendente-commit-569c61c3fbf7
tags:
  - "#auto-memory/project"
---

# dex-ppirtv-0060-cura-porteira-pendente-commit

Espelho da auto-memory do host ZCode (arquivo dex-ppirtv-0060-cura-porteira-pendente-commit.md, tipo project).

dex-PPIRTV ISSUE-LOCAL-0060 CURADA, COMMITADA bbd2b31 E PUSHEADA (2026-12-08): linhaDesafio() filtra < 20 chars, teste 400 variantes, réplicas vitest atualizadas (gotcha: réplicas stale quebram 3 testes), CAPACITY reavaliacao_porteira_desafio_0060_20261208, gates verdes no hook, push OK; CI vigia armado

GO-PADRAO do dono (2026-12-08) — **CONCLUÍDO**: cura da ISSUE-LOCAL-0060 commitada em `bbd2b31` e pusheada (`8e8cca2..bbd2b31 main -> main`) no dex-PPIRTV com TODOS os gates do hook verdes (playbook FRESCO, CAPACITY PASS, types, CRG fresh gate).

**Entregue no commit (7 arquivos, 184+/19−):**
- `spt-kit/porteira-repertorio.mjs` — `linhaDesafio()` com `MINIMO_DESAFIO = 20` (filtra linhas < 20 chars aparados; sem elegível → desafio `null`, NAO MEDIDO honesto) + wording da recusa `-nao-vazia` → `-elegivel`.
- `spt-kit/tests/porteira-desafio.test.mjs` (novo): propriedade 400 variantes / `--red` detector / `--degenerado`.
- `tests/spt-kit-porteira-repertorio.test.ts` + `tests/spt-kit-porteira-paridade-off-by-one.test.ts` — réplicas atualizadas (ver gotcha abaixo), 12/12 GREEN.
- `CAPACITY.md` (seção `## Reavaliação — porteira deriva o desafio só entre linhas elegíveis`) + `CAPACITY.receipt.json` (key `reavaliacao_porteira_desafio_0060_20261208` + snapshot: fotografia_id/head/generated_at/suite). **Armadilha do recibo:** `json.dump(indent=2)` reformatou o arquivo inteiro (diff 5181 linhas) — original é `indent=1`; restaurar do HEAD e reaplicar preservando o formato (diff honesto: 23+/8−).
- `CHANGELOG.md` — entrada 0060 no topo do [Unreleased].

**Gotcha da cura (achado forte):** ao mudar a derivação da porteira, os TESTES vitest irmãos quebram por **réplicas stale** — `linhaDesafioFixture()` (S13) e `desafioContador()` (paridade) espelhavam o contador antigo (todas as não-vazias); a réplica divergindo produz recibo com trecho errado e `--conferir` reprova (a paridade em si continuava íntegra — `linhaDesafio()` é computada uma vez e consumida pelos dois modos). Sintoma: `expected 3 to be 1` + stderr com 1 achado inesperado. Cura: réplica espelha o contador VIGENTE da fonte.

**Suíte viva honesta:** 1161 passed | 15 failed | 4 skipped (1180), 109 arquivos — as 15 falhas são de playbook (issue-0030 ×5, issue-0042/43 ×3, issue-local-0031 ×7) em estado em voo de OUTRA janela (fora do escopo; declaradas no CAPACITY.md). Log: `.agents/TEMP/0060-porteira-desafio/suite-full.log` (gitignored, com DONO.txt).

**Prova real (ER-04):** trilho CRG `71dfe17f` passou a derivar linha 45/78 com trecho de 99 chars (antes `## uv (reviewed)`, 16 chars). Issue 0060 fechada no TRACKER com hash do commit + push. CI do `bbd2b311` com vigia armado no fim do bloco.

**Como retomar (se algo abrir de novo):** issue 0060 no TRACKER do dex-PPIRTV tem o rastro integral; follow-up cosmético declarado (mensagem do ramo sem-elegíveis diz "ausente").

- gatilho: PPITV-0060-PENDENTE-CAPACITY

Relaciona: [[receipt-testemunha-formas-por-branch-porteira-vs-verificador]], [[crg-issue-0011-identity-js-update-resolvido]].

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^dex-ppirtv-0060-cura-porteira-pendente-commit-569c61c3fbf7-content
