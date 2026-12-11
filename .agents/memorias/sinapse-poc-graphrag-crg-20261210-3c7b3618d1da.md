---
implementation_version: v2
layer: L2
slug: sinapse-poc-graphrag-crg-20261210-3c7b3618d1da
tags:
  - "#auto-memory/project"
---

# sinapse-poc-graphrag-crg-20261210

Espelho da auto-memory do host ZCode (arquivo sinapse-poc-graphrag-crg-20261210.md, tipo project).

SINAPSE (POC GraphRAG do CRG) CONCLUÍDA 2026-12-10: commit LOCAL 9ab31418 na branch graphrag-poc (SEM push — repo PUBLIC/isFork:false); RED 8→GREEN 8/8 + doctor ligado + prova real 15 resumos; contraprova DECISIVA: main = 333 failed/7831 passed IDÊNTICA à branch → zero regressão, falhas de ambiente pré-existentes; próximo delta: NIM real, igraph no wheel, ponte SPG --crg

# SINAPSE — POC GraphRAG do CRG (GO TOTAL do dono, 2026-12-10)

Batismo pelo dono (literal): **SINAPSE = Sistema de Sumários Semânticos por Comunidade + local/global search do CRG**. "já é sucesso". Laudo entregue ao registry (resp-20261210-graphrag-laudo-crg-r1) + GO TOTAL para Trilho `.agents/PLAN-TASKS/2026-12-10-sinapse-poc.md`, branch `graphrag-poc`.

## Laudo (medido, não presumido)

- **Fork tem 80% do esqueleto GraphRAG**: Leiden via igraph com seed fixo (`communities.py` l.3-48, DETECTOR_LEIDEN) + fallback directory-based sem igraph · tabela `communities` (parent_id/cohesion) · naming heurístico (classe dominante >40%, prefixo, keyword — l.93-134) · `community_summaries` (migração 15, l.338: community_id/name/purpose/key_symbols/risk/size/dominant_language) · `embeddings.py` com 4 provedores (Local sentence-transformer/Google/MiniMax/OpenAI-compatível, ABC plugável) · `search.py` híbrida FTS5(BM25)+vetores · `wiki.py` wiki POR COMUNIDADE 100% mecânica · MCP FastMCP (main.py, ~20+ tools) · `neighbourhood.py` (k-hop + path-between-symbols) · `flows` com criticality.
- **`community_summaries` = ESQUELETO ÓRFÃO DO UPSTREAM**: criada por Tirth 2026-04-06 (1df51833), leituras dropadas por ele em 2026-11-06 ("drop three tables **nothing reads**"). No fork: ZERO writers/readers. No grafo real dex-PPIRTV (wheel dex.4): a tabela NEM EXISTE (migração 15 não alcançou o wheel).
- **Upstream tirth8205**: 0 issues de graphrag/community/leiden (últimas 30 são parsers Go/C++/Java/SQL); dropou a tabela como peso morto. **PR upstream não faz sentido — o fork anda À FRENTE.**
- **Achado crítico**: o grafo real dex-PPIRTV rodou no FALLBACK directory-based (igraph ausente no ambiente do gate) — comunidades por PASTA, não por coesão. **igraph é dependência dura do valor GraphRAG.**
- NENHUMA chamada LLM em todo o code_review_graph/ (design determinístico da casa) — por isso o provedor de resumo é plugável.

## POC executada (branch graphrag-poc, commits LOCAIS — SEM PUSH)

- **RED provado**: `tests/test_community_summaries.py` (8 testes) — 8 failed sem implementação.
- **GREEN**: `code_review_graph/community_summaries.py` — `SummaryProvider` ABC + `ExtractiveProvider` (determinístico: nome/coesão/tipos/símbolos ordenados/arquivos) + `NIMSummaryProvider` (slot opt-in, NotImplementedError) + `build_summaries` (INSERT OR REPLACE idempotente) + `ask_local` (rank por overlap de termos) + `ask_global` (outline map-reduce) + `sinapse_warnings[_conn]` (igraph ausente / summaries stale) + `ask_from_repo_root` (auto-build no 1º uso).
- **Encaixes**: cli.py (help table, argparse community-summary/ask com --mode/--limit, elifs no dispatch, helper `community_summary_text` antes do `def main`) · main.py (tool MCP `community_ask` readOnly aditiva antes de get_minimal_context_tool, `_community_ask_sync` → `ask_from_repo_root`).
- **A-04 prova real**: cópia do graph.db do dex-PPIRTV (4965 nós) → **15 resumos** via extractive; ask local ranqueou 3 comunidades (score 5) para pergunta do spt-kit; ask global outline 15/15. Script: `.agents/TEMP/sinapse-poc/prova-real.py` (TEMP com DONO).

## PUSH CONDICIONADO (correção de identidade do repo)

Registry mediu: `dex-agent/dex-code-review-graph` é **visibility: PUBLIC e isFork: FALSE** — é repo INDEPENDENTE (correção da própria registry), não fork. Push nele = **publicação pública**. Branch `graphrag-poc` fica LOCAL até o dono decidir (privatizar OU publicar como open source). Trabalhar como se push não existisse.

## Pendências / próximo delta (estado pós A-04, 10/12 tarde)

1. **Regressão da suíte inteira na branch: 333 failed | 7831 passed | 1180 skipped** — spot-check provou que classes dela falham NA MAIN também (test_tool_suggestion_names ERROR + test_derived_data_fallbacks 2 failed na main, sem a POC); **contraprova da suíte inteira NA MAIN em background** no fechamento do laudo — o laudo final compara os números e declara pré-existente vs regressão (meu código é aditivo; nada de código de outras janelas entrou no CRG desde o CI verde de 08/12).
2. **Doctor wiring pendente**: `sinapse_warnings` implementado e testado (8/8), mas a chamada dentro do `check_graph` do doctor.py ainda não foi ligada.
3. **Commit local A-05 pendente** (só depois da contraprova — laudo final compara e declara).
4. **Próximo delta declarado**: NIMSummaryProvider real (LLM opt-in por config key) · ponte SPG `spg-query --crg` por REFERÊNCIA viva (nunca fundir grafos — SPG contexto/CRG código, composição só na resposta) · igraph no wheel/ambiente do gate.
5. follow-up: migrar o grafo real do dex-PPIRTV para o schema 15 (community_summaries não existe no wheel dex.4).

## Estado em voo (10/12 fim de tarde, pós pedidos do dono)

- **Contraprova na main EM CURSO** (~29min): o worktree do CRG foi alternado para `main` durante a corrida e VOLTA para `graphrag-poc` quando terminar — conferir `git branch --show-current` antes de qualquer trabalho.
- **Doctor wiring adiado COM motivo**: editar doctor.py no meio da corrida da suíte na mesma árvore corromperia a medição — só ligar após a contraprova pousar.
- **Áudio explicativo enviado ao dono** (@agent-audio, voz do Chato/AntonioNeural via edge recuperado): explica exatamente o que está em curso — SINAPSE verde na branch, contraprova classificando as 333 falhas, push contido por repo público.
- **Novas plaquinhas no AGENTS global lidas nesta janela** (já vigem, não duplicar): `PROIBIDO-PRESUMIR-MEDIR-ANTES-DE-AGIR` (GO 261210, "quem presumir é bunda mole") · `PUSH-SO-SOB-PALAVRA` (push opt-in por repo — alinha com o push condicionado do SINAPSE) · `DESPACHO-PELA-REGENTE` APOSENTADA (regente hibernada; escolha de agente = AGENTES-DO-DISCO-INDEX + chamada direta) · `INICIAR-ESPECIFICAR-PRA-IDENTIFICAR` promovido a contrato global.

## Gotchas de execução medidos na A-02..A-04 (para os próximos testes/POCs do CRG)

- `GraphStore.__init__` recebe SÓ o `db_path` (2 args = TypeError); `upsert_node` quer **NodeInfo**, não GraphNode — fixture precisa gravar via `store.upsert_node(NodeInfo(...), "fixture")` e devolver o `id` real.
- `store_communities` casa membros por `qualified_name` — o `members` das comunidades tem que ser os qualified_names gravados.
- Heredoc bash COME a barra dupla de regex JS: `a.replace(/\\/g, "/")` vira sintaxe inválida no .mjs escrito por heredoc — usar `split(path.sep).join("/")`.
- `$?` depois de um pipe captura o ÚLTIMO comando do pipe (tail), não o comando real — medir exit direto ou sem pipe.
- Status intermediário do SINAPSE devolvido ao registry a pedido (resp-20261210-sinapse-status-intermediario-crg) — registry estava aguardando.

Relaciona: [[metodo-iniciar-especificar-identificar-20261209]], [[dex-ppirtv-0059-dependencias-desenho-20261209]], [[registry-telefone-sessao-consulta-por-porta]].


## FECHAMENTO (2026-12-10 noite — sess_483cbdbc)

- **Contraprova DECISIVA**: suíte inteira NA MAIN = **333 failed | 7831 passed | 8 errors** (29min) — IDÊNTICA à branch graphrag-poc → **zero regressão da POC**; as 333 são ambiente pré-existente (spot-check com 2 arquivos provou na main antes).
- **Doctor LIGADO**: avisos SINAPSE (igraph ausente / summaries stale) inseridos no check_graph como findings informativos (INFO + try/except — wheel antigo sem SINAPSE não derruba o doctor); 8 SINAPSE + 39 doctor-skipped verdes.
- **A-05 commit LOCAL**: 9ab31418 na graphrag-poc (porta fechar-git SEM -Push; push: SEM-UPSTREAM no recibo). Trilho CONCLUÍDO, INDEX/ACTIVE atualizados.
- **Áudio 1922**: explicação do trabalho corrente ao dono, voz AntonioNeural SEM fallback (edge voltou); legenda com repo errado (.agents em vez de code-review-graph) — cura: passar --repo explícito no despacho de áudio.

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^sinapse-poc-graphrag-crg-20261210-3c7b3618d1da-content
