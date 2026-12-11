---
implementation_version: v2
layer: L2
slug: onda3-auditoria-crg-20261210-af3e576c5f6f
tags:
  - "#auto-memory/project"
---

# onda3-auditoria-crg-20261210

Espelho da auto-memory do host ZCode (arquivo onda3-auditoria-crg-20261210.md, tipo project).

ONDA 3 auditoria do CRG (2026-12-10, missão via registry) CONCLUÍDA: sha do PROMPT 616f725c confirmado; acervos frescos (1 combinado vivo, 0 demandas); testezinho frio APROVADO 3/3 (glm53-flash-leve SEM AGENTS executou TERMO-SET/fonte/declaração) — descoberta: CRG DOC NÃO está instalado no repo CRG (checagem crg_doc_stale auto-marca n-a); commits a0b23a20+b4b61111 pushados; gotchas da porta fechar-git: EVIDENCIAS em SUBPASTA é ignorada (negação !*.md não desce) e PLAYBOOK drift de fonte editada por OUTRA janela

Missão ONDA 3-auditoria (2026-12-10, via registry sess_01f8e221) executada nos 4 passos, devolutiva entregue (accepted):

1. **Auditoria de acervos do CRG:** COMBINADOS = 1 ficha viva (`INICIAR-ESPECIFICAR-PRA-IDENTIFICAR`, fixada 09/12, em uso — sem emenda) · DEMANDAS = 0 fichas. Nada envelheceu.
2. **PROMPT-ABERTURA-JANELA**: sha256[:8] = `616f725c` = exatamente o esperado (lote ONDA 3 do registry — TERMO-SET U1-U9 no disco).
3. **Testezinho frio APROVADO 3/3** (subagente `agent-glm53-flash-leve`, injectAgentsMd=false, ficha levava o protocolo de casa): 6 termo-sets literais com alargamento em 0-hit; abriu `.agents/receipts/fechamento-261210.json:132-139` e provou com `ls`; declarou desconhecidos como hipótese. **Descoberta fria: o CRG DOC NÃO está instalado no repo CRG** — a checagem `crg_doc_stale` existe nos recibos e se auto-marca `n-a/applies:false` ("sem manifesto em .agents/GRAPHIFY/crg-doc/current/CURRENT.json"); instalar o DOC é FRENTE DO REGISTRY, se o dono quiser. Registro: `.agents/EVIDENCIAS/TESTEZINHO-FRIO-onda3-261210.md` (commitado b4b61111).
4. **Dívida evolutiva paga** (closeout no_candidate valid=true gravado PÓS-início da intervenção) + commits `a0b23a20` (missão anterior) e `b4b61111` (auditoria) pushados, rev-list 0.

**Gotchas da porta `fechar-git.ps1` medidos neste bloco:**
- **EVIDENCIAS em SUBPASTA é ignorada**: o .gitignore exclui `/.agents/EVIDENCIAS/*` (o diretório) e a negação `!*.md` NÃO desce em diretório ignorado — registro .md em subpasta morre no `git add`. Cura: arquivo .md na RAIZ de `.agents/EVIDENCIAS/`.
- **PLAYBOOK drift de fonte editada por OUTRA janela**: a irmã emendou o AGENTS.md (lei 11) e a fonte mudou sem regeneração — o hook do playbook recusa o SEU commit. Cura: `--write` + `--check` FRESCO + par PLAYBOOK.md/index.json NO commit da porta (2ª vez que a lição se repete com editor diferente).
- **Recibo dex-git-fechamento (com_porta)**: schema_lido = citação da porta + execução do `--schema` (trecho PowerShell tem DOIS espaços após o ':' — copiar literal); skill_carregada = citação DISTINTA da mesma porta.
- O gate também valida: HANDOFF precisa de rótulo `Ultima atualizacao: <data>` (inferência sola com commit de outra janela) e TEMP do repo arquivada por classe (`arquivar-temp.py --repo . --aplicar` → LIXEIRA/MANIFEST).

Relaciona: [[metodo-iniciar-especificar-identificar-20261209]], [[dex-ppirtv-0059-dependencias-desenho-20261209]], [[trilho-temp-fora-do-repo-fechado-stale-20261209]], [[sinapse-poc-graphrag-crg-20261210]].

## Continuação do dia 10/12 (mesma sessão, pós-auditoria)

- **Auditoriazinha do derivado novo (2 tubos)**: conferências batidas (0 REGRA-0-RECIBO no JANELA, 0 caixa-lab no INJECAO, marcadores presentes) e derivado **INJECAO versionado** em `f24b42a2` com negação no .gitignore; INDEX de combinados NÃO mudou pós-14h (sem regen --raiz). **Anomalia de ferramenta reportada ao registry**: rg 15.2.0 local casa `<` (8×) e `radio-comando` (4×) na MESMA linha mas **não casa `</` (0×)** — bytes ASCII puros provados por python/tail (3× `</radio-comando>`); provável quirk do rg ou CRLF misturado no regen em ciclo do INJECAO; conferir com grep de vocês.
- **Espelhos PROMPT-ABERTURA commitados**: `e06c20d0` (bb58c8eb — combinado 7 TELEFONE auto-identifica + OpenSession acorda com mesma chave + lei 7 schema antes de criar) e `0750303b` (v2 34444b96 — lei 7 reposicionada antes da nota do carimbo, combinados 4/5 com agentes fixos @agent-fechamento/@agent-audio, bloco "Especialistas fixos" apontando agentes-fixos.json como fonte viva).
- **Edge-TTS recuperado** (10/12): briefing 1905 saiu `pt-BR-AntonioNeural` sem fallback — pendência 16 do painel resolvida (issue 0259 do fallback-perde-voz segue aberta no registry).

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^onda3-auditoria-crg-20261210-af3e576c5f6f-content
