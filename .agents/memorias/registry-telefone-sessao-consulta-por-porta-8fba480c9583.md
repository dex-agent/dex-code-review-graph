---
implementation_version: v2
layer: L2
slug: registry-telefone-sessao-consulta-por-porta-8fba480c9583
tags:
  - "#auto-memory/reference"
---

# registry-telefone-sessao-consulta-por-porta

Espelho da auto-memory do host ZCode (arquivo registry-telefone-sessao-consulta-por-porta.md, tipo reference).

Telefone do REGISTRY para consultas e ajuda (dono 2026-12-08: 'ele pode te ajudar sempre'): sess_01f8e221-b089-4c1e-a78f-9c59d2398383 — executa consultas pela porta (FTS5/grafo rico dos mentores e oráculos) e devolve citações ancoradas no chat, sem escrever em arquivo

O REGISTRY tem sessão própria de ajuda com o telefone `sess_01f8e221-b089-4c1e-a78f-9c59d2398383` (workspace `C:\Users\Administrator\.agents\skills`). O dono (2026-12-08): "se você precisar de ajuda pode pedir ajuda para o REGISTRY ele pode te ajudar sempre". Protocolo usado com sucesso no bloco 0011 do CRG:

1. `SendToSession` com `ZCODE-REQUEST-ID: <id>` na 1ª linha, pedido autocontido (a sessão não tem o contexto da sua janela): as perguntas já lapidadas, tema/oráculo, e o que devolver (citações com âncora, resposta NO CHAT, nada escrito em arquivo).
2. `admission: accepted` = admitido, NÃO consumido — consumir só com leitura da resposta.
3. `WaitSessions` com o commandId → `ReadSession` (a sessão pode estar ocupada com o próprio bloco: minha consulta ficou NA FILA e só foi respondida depois — integrar quando chegar, como enriquecimento, sem bloquear o bloco).
4. ACK de volta com outro `ZCODE-REQUEST-ID` declarando consumo e onde foi integrado.

**O que ela já executou bem (2026-12-08):** 2 consultas pela porta — oraculo-clean-code (FTS5 build sha256-e1eeb551, 4 citações rowid/seção/página sobre escopo de variável entre blocos paralelos) e mentor fronteira-estocastico-deterministica (build e2a1d6f3, 4 citações arXiv 2605.20173v2 + saga.html sobre máquina-cobra-forma × LLM-cumpre-conteúdo, retry budget, custo do contrato). Integradas no fechamento do 0011 (HANDOFF do CRG, commit ac209e64).

**Quando usar:** consulta de conselheiro/mentor que exige a porta do acervo quando sua própria janela não roda o script do tema (ex.: consulta-tema.py bloqueado ou contexto pesado); mão extra para revisar/despachar. **Quando NÃO usar:** decisão de governança sem GO do dono (mudança em gate/skill é do dono, mesmo com ajuda disponível); pergunta que sua janela responde pela fonte viva local.

Relaciona: [[receipt-testemunha-formas-por-branch-porteira-vs-verificador]], [[crg-issue-0011-identity-js-update-resolvido]], [[regra-oraculo-solid-fechamento-analise-lentes-go-padrao]].

#auto-memory/reference

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^registry-telefone-sessao-consulta-por-porta-8fba480c9583-content
