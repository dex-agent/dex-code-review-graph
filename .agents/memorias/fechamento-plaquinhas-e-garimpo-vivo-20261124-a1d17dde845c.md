---
implementation_version: v2
layer: L2
slug: fechamento-plaquinhas-e-garimpo-vivo-20261124-a1d17dde845c
tags:
  - "#auto-memory/project"
---

# fechamento-plaquinhas-e-garimpo-vivo-20261124

Espelho da auto-memory do host ZCode (arquivo fechamento-plaquinhas-e-garimpo-vivo-20261124.md, tipo project).

Bloco de garimpo vivo (2026-11-24): as duas regras do dono (APRENDIZADO-MEMORAVEL-CONTINUO e AUTO-MEMORY-ZCODE-GARIMPA-DEX-MEMORIA) existiam só no AGENTS global e viraram ponteiro 5W2H no GATILHOS-VIVOS do CRG; ouro novo HANDOFF-DATA-DEPOIS-DA-MEIA-NOITE gravado em memória global + nota citável + napkin; dívida antiga de notas estacionada com quando

Em 2026-11-24 o dono pediu explicitamente: usar `$entrevista-com-docs`, `$interrogador-documental` e `$investigador-socratico` em modo auto de investigação de contexto vivo fora de contrato e memória, com `$garimpeiro` e `$estacionamento` ativos; gravar ouro forte no padrão canônico sem permissão; NOTAVEL em `$dex-notas-citaveis`; validar L1↔L2/L1↔L3 com `$consciencia-memorias`; e **colocar nas plaquinhas para não precisar repetir o pedido**, com as frases exatas `APRENDIZADO-MEMORAVEL-CONTINUO` e `AUTO-MEMORY-ZCODE-GARIMPA-DEX-MEMORIA`.

**Diagnóstico medido:** `rg` das duas regras nas superfícies quentes do CRG (`GATILHOS-VIVOS.md`, `HANDOFF.md`, `napkin.md`, `AGENTS.md`) devolveu 0; no AGENTS global cada uma tem 4 hits. Ou seja: regra gravada no global, mas janela fria do projeto não a achava.

**Cura aplicada (commit `1bec61aa`, CI success):**
- Ponteiro 5W2H no `.agents/GATILHOS-VIVOS.md` para as duas regras (Quem/O quê/Por quê/Onde/Quando/Como/E se??), sem copiar o contrato denso — ponteiro, não segunda verdade.
- Ouro novo `HANDOFF-DATA-DEPOIS-DA-MEIA-NOITE`: rodapé do HANDOFF com data de abertura derruba `memoria-viva` quando o bloco atravessa a meia-noite (evidência "declarado 23/11 < último commit 24/11"). Foi para memória global (L1→L2 validado 1/1), nota citável pelo gate (`handoff-data-depois-da-meia-noite`) e napkin com `Faça em vez disso`.
- Reforço sem id novo: relato de subagente é hipótese até conferir o arquivo que ele gravou (o relatório dizia 21 itens em voo; `TRIAGEM.json` dizia 18).
- Dívida antiga do acervo de notas (`2026-11-10-padrão-quiz-exaurir-recomendado`, 2 findings no gate) estacionada em `.agents/ESTACIONAMENTO/` com dono e `review.after: 2026-12-01`.
- Playbook regenerado no mesmo corte; relatório em `.agents/receipts/garimpo-vivo-20261124/RELATORIO.md`.

**How to apply:**
- Se o dono pedir de novo o ritual de fechamento, procurar primeiro a plaquinha local; se não estiver em `.agents/GATILHOS-VIVOS.md`, o drift é da plaquinha, não do dono repetir.
- O fiscal de plaquinhas (`check-plaquinhas.py`) recebe `--target` como **caminho de arquivo**, não como localizador; passar localizador dá `target_exists=false` falso.
- O gate de notas citáveis `emit` envolve o corpo do modelo: não repetir cabeçalho `# [notas-citaveis]`/`Localizador`/`Data` dentro do `corpo`, senão o `check` acusa "requer um Localizador único".
- `check` do acervo inteiro pode estar exit 1 por dívida antiga alheia; para provar o corte novo, conferir que o slug novo não aparece nos findings.
- Gate de evolução: sempre usar o validador do próprio pacote (`<skill>/scripts/validate-evolution-closeout.py`); o de `chato` só aceita `skill: chato`.
- Áudio ao dex-pai neste bloco: motor vivo `motor.py enviar --uso dex-pai --texto-arquivo ... --idempotency-key ...`, voz `pt-BR-FranciscaNeural`, `message_id=1341`; roteiro normalizado (sem léxico/cadência gaúcha) por pedido explícito do dono.

Relaciona: [[regra-repetida-pelo-dono-vira-gate-nao-novo-id]], [[dado-herdado-de-resumo-e-hipotese-reexecutar]], [[espelho-auto-memory-mjs-ferramenta-canonica]], [[sonda-e-script-de-prova-seguem-dex-toolsbook]].

#auto-memory/project

[Voltar às lembranças](../lembranca.md) [[lembranca|Lembranças]]

^fechamento-plaquinhas-e-garimpo-vivo-20261124-a1d17dde845c-content
