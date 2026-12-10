---
implementation_version: v2
layer: L2
slug: crg-bootstrap-retomada-divergencia-playbook-2026120-6cffa17ee5af
tags:
  - "#auto-memory/project"
---

# crg-bootstrap-retomada-divergencia-playbook-20261208

Espelho da auto-memory do host ZCode (arquivo crg-bootstrap-retomada-divergencia-playbook-20261208.md, tipo project).

dex-bootstrap NORMAL instalado, ACEITO e COMMITADO no CRG (2026-12-08, f5757674, CI 21/21 success): PROMPT-ABERTURA-JANELA + motor tools/pos-compactacao.py + acervos COMBINADOS/DEMANDAS em disco; divergência dos 7 arquivos de playbook resolvida pelo REGISTRY como DESENHO DOCUMENTADO (merge desde a cura do lost-update a0b4f63805e9: templates vencem scripts byte-a-byte, hook preservado com 1 anexo, projeções derivadas regeneradas) — 3 provas batidas antes do commit

Bootstrap NORMAL do `dex-bootstrap` rodado no CRG em 2026-12-08 (sem `--upgrade-agents` — AGENTS próprio do CRG intacto; idempotente: nada existente sobrescrito pelo motor de seeds). **RESOLVIDO E COMMITADO: `f5757674`** (9 arq, 725+/60−), push `4b7e6c66..f5757674`, CI success 21/21 (run 48191972607).

**Resolução da divergência (REGISTRY sess_01f8e221 revisou):** o merge é DESENHO DOCUMENTADO do dex-playbook-entrada desde a cura do lost-update `a0b4f63805e9` (3 testes lá) — templates vivos vencem nos 2 scripts (byte-a-byte conferido), hook existente PRESERVADO com 1 anexo (0 remoções; o anexo é o gate `--check` documentado), projeções são derivadas e regeneradas. 3 provas pedidas pelo REGISTRY e batidas nesta sessão: (1) hook só anexo; (2) projeção FRESCO exit 0 (após regen `--write` — a delegação deixou drift porque as pontes no AGENTS chegaram depois da regen); (3) scripts idênticos aos templates vivos em `templates/` (o caminho `tools/playbook/` citado na revisão NÃO existe no pacote). 8º arquivo: AGENTS.md com pontes = 56+/0−. Silêncio no quiz do dono = recomendada (regra oraculo-solid); sweep de segredo com controle positivo real (1ª rodada falhou: `-E` do rg é encoding, não regex — usar `grep -ciE`).

**O que o bootstrap deixou:**
- **Criados (4):** `.agents/PROMPT-ABERTURA-JANELA.md` (núcleo dia-0 da retomada 2C: fluxo de abertura + REGRA 0 + PONTOS DE PASSAGEM + seção `COMBINADOS VIVOS` com contador 1..N — **contagem 0 é válida**, pactos nascem pelo dex-combinados), `.agents/LIXEIRA/MANIFEST.md`, `.agents/AUDITORIAS/EVIDENCIAS/.gitkeep`, `.agents/TEMP/.gitkeep`.
- **Motor de retomada:** `tools/pos-compactacao.py` instalado e provado — `--auto` exit 0 (recibo em `evidencias/pos-compactacao/recibo-<sess>.md`) e `--checar` exit 0 ("REGRA 0: QUITADO — 8 compactações nesta máquina, retomada rodou depois").
- **Acervos por delegação:** `.agents/COMBINADOS/INDEX.md` + `.agents/DEMANDAS/INDEX.md` mínimos (árvore 2-sentidos) + **pontes no AGENTS.md — só as pontes** (DEMANDAS/COMBINADOS); o resto do AGENTS do CRG intacto, como o dono ordenou.
- **Pulados:** README, INDEX, .gitignore, ACTIVE, HANDOFF, PLAN-TASKS, PENDENTES, napkin, lembranca — tudo existente preservado.

**DIVERGÊNCIA parada na árvore (dono mandou reportar e PARAR — nada commitado):** a delegação do playbook atualizou **7 arquivos que já existiam** com conteúdo próprio (285 insertions): `tools/playbook/generate-playbook.py` (+193), `judge-playbook.py` (+31), `hooks/pre-commit` (+1), `playbook-sources.txt`, `PLAYBOOK.md`/`index.json` — é a versão canônica atual do `dex-playbook-entrada`, mas o dono leu "nada é sobrescrito" como cobrindo também o playbook. Revisão pedida ao REGISTRY (request `crg-bootstrap-revisao-20261208`, na fila — **consumo não confirmado**).

**How to apply:** próxima janela do CRG decide com o dono: **aceitar** (commit dos 7 + os 4 criados + AGENTS com as pontes — o hook `pre-commit` atualizado passa a cobrar a projeção na versão nova) ou **reverter** (`git checkout --` nos 7 e manter o playbook velho; motor/acervos/núcleo ficam). NÃO commitar sem a decisão. O recibos do motor e o `--checar` (REGRA 0 QUITADO) já provam que a retomada funciona com o estado atual do disco.

**Armadilha do recibo pago (dex-testemunha):** o molde do porteiro aponta `saida_em` para um caminho que pode não existir — gravar a saída da leitura no arquivo real e apontar `saida_em` para ele; e o verificador CLI precisa de `--base skills=<registry>` sempre que alguma testemunha usar o apelido `skills#` (sem a base, testemunhas de span válidas viram `fonte_nao_resolvida`).

- gatilho: BOOTSTRAP-CRG-DIVERGENCIA-PLAYBOOK

Relaciona: [[receipt-testemunha-formas-por-branch-porteira-vs-verificador]], [[crg-issue-0011-identity-js-update-resolvido]], [[dex-ppirtv-0060-cura-porteira-pendente-commit]].

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^crg-bootstrap-retomada-divergencia-playbook-2026120-6cffa17ee5af-content
