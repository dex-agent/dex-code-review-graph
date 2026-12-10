---
dex_contract: spt
version: 3
status: 'CONCLUIDO'
owner: 'paula-planeja-spt (desenho) — bancada CRG sess_483cbdbc (GO TOTAL do dono, push condicionado: branch local ate decisao de visibilidade)'
date: '2026-12-10'
workspace: 'C:/CodexProjetos/code-review-graph'
abertura:
  contexto: 'Laudo GraphRAG (resp-20261210-graphrag-laudo-crg-r1): o fork tem 80% do esqueleto GraphRAG (Leiden/communities/embeddings/hybrid search/wiki mecanica) e a tabela community_summaries (migracao 15, l.338: community_id, name, purpose, key_symbols, risk, size, dominant_language) esta OCRA — zero writers/readers, herdada do upstream que a dropou como "nothing reads". Projeto batizado SINAPSE pelo dono (GO literal 261210).'
  ferramentas: 'igraph 1.0.0 instalado na .venv (uv pip) · pytest 8.4.2 · grafo real dex-PPIRTV (4965 nos, 15 comunidades) para prova em copia · search.py hibrida FTS5+vetores (precursor local search) · EmbeddingProvider ABC como molde do SummaryProvider'
  mentor: 'mentor-documental-graphrag (corte 159 em producao no AC, ~1h) valida o fundamento arXiv 2404.16130 quando pousar; desenho segue os 5 fundamentos cravados pelo registry na missao'
  fronteira: 'na — ExtractiveProvider e deterministico (nomes+docstrings+top-simbolos); NIMSummaryProvider e opt-in por config e NAO entra na POC (so o ABC e o slot); todo criterio conferido por comando'
origin: 'GO TOTAL do dono (literal: "autorizo sim e autorizo push tambem privado e ja coloca um nome legal pois isso ja e sucesso") + correcao do registry: o repo e PUBLIC e isFork:false → PUSH CONDICIONADO, branch local ate decisao de visibilidade'
goal:
  id: 'sinapse-poc-2026-12-10'
  title: 'SINAPSE — Sumarios Semanticos por Comunidade + local/global search do CRG (POC RED-GREEN na branch graphrag-poc)'
  objective: 'Encher a tabela orfa community_summaries com provedor plugavel (extractive deterministico default), expor community-summary + ask (local/global) no CLI e community_ask no MCP, doctor com 2 avisos, tudo provado RED-GREEN e medido no grafo real em copia'
context: 'O upstream dropou as leituras da tabela ("nothing reads"); o fork herdou o esqueleto e e quem pode reanima-lo com conteudo semantico'
problem: 'Comunidades Leiden com nomes heuristicos e sem resumo; consultas globais exigem conhecer todas as comunidades; igraph ausente degrada para comunidades por pasta'
decision: 'SummaryProvider ABC (ExtractiveProvider deterministico default; slot NIMSummaryProvider opt-in sem chamada real na POC) + build_summaries + CLI community-summary/ask + tool MCP community_ask aditiva + doctor com 2 avisos; branch graphrag-poc, commits LOCAIS, SEM push (repo PUBLIC, isFork:false)'
scope:
  include:
    - 'code_review_graph/community_summaries.py (SummaryProvider ABC + ExtractiveProvider + build_summaries + slot NIM)'
    - 'cli.py: comandos community-summary e ask (local/global)'
    - 'main.py: tool MCP community_ask (readOnly, aditiva)'
    - 'doctor.py: aviso igraph ausente + aviso summaries stale'
    - 'tests/test_community_summaries.py RED-GREEN'
    - 'prova em copia do grafo real dex-PPIRTV (4965 nos, 15 comunidades)'
  exclude:
    - 'chamada LLM real (NIMProvider so o slot, opt-in futuro)'
    - 'push (branch local ate o dono decidir visibilidade do repo PUBLIC)'
    - 'mexer em src/ existente fora dos pontos listados'
    - 'ponte SPG (proximo delta; a decisao do dono autoriza a meu criterio — fica declarada)'
requirements:
  - id: REQ-01
    statement: 'build_summaries preenche a tabela orfa com provedor deterministico'
    criteria:
      - id: C-01
        statement: 'apos build_summaries, community_summaries tem uma linha por comunidade com purpose nao vazio'
      - id: C-02
        statement: 're-execucao e idempotente (INSERT OR REPLACE, zero duplicata)'
      - id: C-03
        statement: 'duas execucoes produzem o MESMO purpose (determinismo do ExtractiveProvider)'
  - id: REQ-02
    statement: 'A consulta local/global responde pela linha de comando'
    criteria:
      - id: C-04
        statement: 'community-summary <id> imprime o resumo da comunidade'
      - id: C-05
        statement: 'ask "<pergunta>" --mode local retorna comunidades ranqueadas com resumo e top simbolos'
      - id: C-06
        statement: 'ask --mode global retorna o reduce (outline de todas as comunidades)'
  - id: REQ-03
    statement: 'O MCP e o doctor enxergam o SINAPSE sem quebrar o que existe'
    criteria:
      - id: C-07
        statement: 'tool MCP community_ask existe e e readOnly'
      - id: C-08
        statement: 'doctor avisra igraph ausente e summaries stale quando aplicavel'
  - id: REQ-04
    statement: 'Prova no mundo real e rastro'
    criteria:
      - id: C-09
        statement: 'build_summaries roda numa COPIA do grafo real dex-PPIRTV e preenche as 15 comunidades'
      - id: C-10
        statement: 'RED provado antes do GREEN (testes falham sem a implementacao)'
plan:
  - 'A-01: branch graphrag-poc + trilho + igraph na venv'
  - 'A-02: RED (tests/test_community_summaries.py falha sem implementacao)'
  - 'A-03: GREEN (community_summaries.py + cli + doctor + mcp)'
  - 'A-04: prova em copia do grafo real + commit local na branch'
tasks:
  - id: A-01
    action: 'Branch graphrag-poc, trilho SINAPSE, igraph 1.0.0 na venv (feito)'
    covers: [REQ-04]
    done_when: [C-10]
    depends_on: []
    evidence_requirements:
      - id: ER-01
        proves: [C-10]
        method: command
        procedure: 'git branch --show-current'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-02
    action: 'Escrever tests/test_community_summaries.py (T1-T7) e rodar ANTES da implementacao'
    covers: [REQ-01, REQ-02, REQ-03]
    done_when: [C-10]
    depends_on: [A-01]
    evidence_requirements:
      - id: ER-02
        proves: [C-10]
        method: command
        procedure: '.venv/Scripts/python -m pytest tests/test_community_summaries.py -q'
        expectation:
          kind: command_exit
          expected_exit_code: 1
  - id: A-03
    action: 'Implementar community_summaries.py, comandos CLI, tool MCP e avisos do doctor ate a suite passar'
    covers: [REQ-01, REQ-02, REQ-03]
    done_when: [C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-08]
    depends_on: [A-02]
    evidence_requirements:
      - id: ER-03
        proves: [C-01, C-02, C-03]
        method: command
        procedure: '.venv/Scripts/python -m pytest tests/test_community_summaries.py -q'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-04
    action: 'Provar numa COPIA do grafo real dex-PPIRTV: copiar graph.db para .agents/TEMP/sinapse-poc/, rodar build_summaries + ask local, reportar numeros'
    covers: [REQ-04]
    done_when: [C-09]
    depends_on: [A-03]
    evidence_requirements:
      - id: ER-04
        proves: [C-09]
        method: command
        procedure: 'python -X utf8 .agents/TEMP/sinapse-poc/prova-real.py'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-05
    action: 'Commit LOCAL na branch graphrag-poc (SEM push — repo PUBLIC, decisao de visibilidade e do dono) e laudo final com o estado da branch'
    covers: [REQ-04]
    done_when: [C-10]
    depends_on: [A-04]
    evidence_requirements:
      - id: ER-05
        proves: [C-10]
        method: command
        procedure: 'git log graphrag-poc --oneline -3'
        expectation:
          kind: command_exit
          expected_exit_code: 0
closure_gates:
  - 'RED provado antes do GREEN (A-02 exit 1)'
  - 'suite test_community_summaries verde (A-03 exit 0)'
  - 'prova em copia do grafo real preenche as 15 comunidades (A-04 exit 0)'
  - 'commits LOCAIS na branch; push NAO executado (condicao do dono)'
risks:
  - 'a janela irma reescreve arquivos compartilhados em ciclo: commit por caminhos explicitos, nunca add -A'
  - 'o grafo real tem comunidades directory-based (igraph ausente no ambiente do gate): a copia roda com igraph instalado — re-build pode renumerar comunidades; a copia isola o efeito'
  - 'ExtractiveProvider sem LLM produz resumo util mas nao semantico-profundo: o slot NIM fica pronto para o proximo delta'
uncertainties:
  - 'o schema do grafo real dex-PPIRTV nao tem a tabela community_summaries (wheel dex.4 anterior a migracao 15): a copia precisa rodar as migracoes do fork ao abrir — se o GraphStore nao migrar automaticamente, o script de prova cria a tabela pelo mesmo CREATE da migracao 15 e declara'
  - 'o formato exato do purpose extractive (ordem dos elementos) e decisao de implementacao da A-03; determinismo e o unico criterio'
gates:
  - 'RED antes de GREEN (A-02); commit LOCAL na branch sem push (condicao do dono); suite nova verde antes de tocar cli/doctor/main'
validation:
  - '.venv/Scripts/python -m pytest tests/test_community_summaries.py -q'
  - '.venv/Scripts/python -m pytest tests -q (regressao da suite inteira)'
execution_prompt: |
  /GOAL Executar o Trilho SINAPSE .agents/PLAN-TASKS/2026-12-10-sinapse-poc.md na branch graphrag-poc: RED (A-02) -> GREEN (A-03) -> prova no grafo real em copia (A-04) -> commit LOCAL sem push (A-05) -> laudo final com estado da branch e proximo delta.
---

# SINAPSE — POC de Sumários Semânticos por Comunidade + local/global search

## Sprint Goal

Encher a tabela órfã `community_summaries` com provedor plugável (extractive determinístico default; slot LLM opt-in), expor `community-summary` + `ask` no CLI e `community_ask` no MCP, doctor com 2 avisos — tudo RED-GREEN na branch `graphrag-poc`, commits LOCAIS (repo PUBLIC, push condicionado à decisão de visibilidade do dono).

## Dependências entre tarefas

```
A-01 (branch+igraph) -> A-02 (RED) -> A-03 (GREEN) -> A-04 (prova real em copia) -> A-05 (commit local + laudo)
```

## Checklist visual

- [x] A-01 branch `graphrag-poc` + igraph 1.0.0 na venv
- [x] A-02 RED: 8 testes falhando medidos
- [x] A-03 GREEN: 8/8 (community_summaries.py + cli + main + doctor)
- [x] A-04 prova real: 15 resumos preenchidos, ask local score 5, ask global 15/15 (exit 0)
- [x] A-05 commit LOCAL `9ab31418` SEM push (push: SEM-UPSTREAM por decisão do dono — repo PUBLIC)

## Scopes

Inclui: `code_review_graph/community_summaries.py` (novo), `cli.py` (2 comandos), `main.py` (1 tool MCP aditiva), `doctor.py` (2 avisos), `tests/test_community_summaries.py` (novo).
Exclui: chamada LLM real, push, `src/` de outras frentes, ponte SPG (próximo delta — decisão do dono me autoriza a escolher; fica declarada).

## Scripts/provas

Prova real: `.agents/TEMP/sinapse-poc/prova-real.py` (cópia do graph.db do dex-PPIRTV + build_summaries + ask local) — TEMP com DONO, não versiona.


## Laudo final (2026-12-10, sess_483cbdbc)

- **RED-GREEN**: A-02 8 failed medido → A-03 8 passed (community_summaries.py novo: SummaryProvider ABC + ExtractiveProvider determinístico + slot NIM opt-in; cli.py `community-summary`/`ask`; main.py tool `community_ask` readOnly; doctor.py avisos SINAPSE informativos no check_graph).
- **Prova real**: cópia do grafo dex-PPIRTV (4965 nós) → 15 resumos extractive; ask local ranqueou 3 (score 5) para pergunta spt-kit; ask global 15/15. Script: `.agents/TEMP/sinapse-poc/prova-real.py` (exit 0).
- **Contraprova de regressão**: suíte inteira na branch (333 failed/7831 passed) == suíte inteira NA MAIN (333/7831, 29min) — **zero regressão da POC**; as 333 são ambiente pré-existente (spot-check provou 2 classes falhando na main).
- **Push**: SEM-UPSTREAM (repo dex-agent/dex-code-review-graph é PUBLIC — visibilidade pendente do dono; branch `graphrag-poc` local com `9ab31418`).
- **Próximo delta declarado**: (1) NIMSummaryProvider real (chamada LLM por comunidade, opt-in); (2) igraph no wheel/ambiente do gate (o grafo real rodou directory-based); (3) ponte SPG `--crg` (referência viva, nunca fusão).
