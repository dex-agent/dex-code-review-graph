---
dex_contract: spt
version: 3
status: 'PRONTO'
owner: 'sessao:zcode (CRG)'
date: '2026-12-08'
workspace: 'C:/CodexProjetos/code-review-graph'
abertura:
  contexto: 'ISSUE-LOCAL-0011 aberto desde 2026-11-23 (Trilho revisao-pr6): incremental_update reparsa so arquivo com hash mudado (incremental.py l.3378 e l.3452); grafo construido antes de uma feature nova de parser nao a recebe pelo update. Provado no issue com Effect.fn: build dex.3 -> [load]; update com parser novo -> [load], files_updated=0; full_build -> [load, scan]. Dois precedentes vivos em incremental.py: csharp_upgrade (l.3248-3260 enfileira por language=csharp quando a metadata diverge de CSHARP_IDENTITY_VERSION=5; l.3599 grava a versao; l.3705 marca identity_rebuild: True) e nested_scope_identity_version (l.169, l.3262-3269, l.3594-3596; padrao mais recente, guarda pendencias que falharam para retentar). Familia JS ja definida em refactor.py:99 e uncertainty.py:77 como {javascript, typescript, tsx}.'
  ferramentas: 'pytest; code_review_graph.incremental (incremental_update, full_build, GraphStore.set_metadata/get_metadata, store.has_nodes_for_language); tests/test_identity_retry.py e tests/test_cpp_overload_identity.py como molde de fixture legacy_repo e de assertions identity_rebuild; doctor.py check_graph (l.535) para o aviso; code-review-graph-cli (query/status) e parser-diff para conferencia manual; preflight.mjs do spt-kit.'
  mentor: 'nao convocado no desenho. Na execucao: design do mecanismo de extensao por linguagem -> oraculo-solid (OCP l.358); duvida de Python stdlib -> mentor-documental-python. Rota: a sessao convoca, so na dificuldade, depois de INTERROGAR-PARA-SOLUCIONAR.'
origin: 'Despacho desp-2026-12-08-desenho-spt-0011: a sessao decidiu a cura (versao de identidade JS/TS/TSX no padrao dos precedentes) e o desenho so organiza.'
goal:
  id: 'identity-js-update-0011-20261208'
  title: 'Grafo antigo recebe feature nova de parser JS/TS pelo update (ISSUE-LOCAL-0011)'
  objective: 'Um grafo construido antes da identidade atual do parser JS/TS/TSX, ao receber incremental_update, reenfileira esses arquivos e passa a conter os nos que o parser atual extrai, com identity_rebuild: True.'
context: 'Repo CRG, Python e a linguagem daqui (R20). nested_scope e csharp ja mexem na mesma funcao e nos mesmos retornos; o fix convive com os dois sem alterar seus testes. Nao ha bump de versao neste bloco.'
problem: 'Um grafo existente nao ganha feature nova de parser JS/TS pelo update, so por full_build.'
decision: 'Adicionar JS_IDENTITY_VERSION e a metadata js_identity_version em incremental.py, enfileirando javascript/typescript/tsx quando a metadata diverge, com pendencias retentadas no padrao nested_scope, mais teste de integracao RED->GREEN e aviso no doctor.'
scope:
  include:
    - 'code_review_graph/incremental.py: constante, chave de metadata, fila de reparsing, gravacao da versao, pendencias de arquivos que falharam, flag identity_rebuild no retorno'
    - 'tests/test_js_identity_version.py novo (nome coerente com test_identity_retry.py), fixture em pasta temporaria criada pelo proprio teste'
    - 'code_review_graph/doctor.py: aviso quando o grafo e anterior a identidade JS'
    - 'CHANGELOG.md Unreleased: nota do update reparsando JS/TS uma vez'
  exclude:
    - 'Generalizar o mecanismo para todas as linguagens de uma vez (C#/C++/nested ja tem)'
    - 'bump de versao, wheel e troca do PATH (proximo corte)'
    - 'parser_diff como gate de CI (classe TRACKER 0012)'
    - 'Vue/Svelte/HTML: ficam fora da familia deste bloco'
    - 'execucao das tasks por este Trilho: a sessao executa'
requirements:
  - id: REQ-01
    statement: 'Teste de integracao reproduz o defeito antes da cura (grafo antigo + update nao traz a funcao nova).'
    criteria:
      - id: C-01
        statement: 'Antes de tocar incremental.py, o teste novo reprova com a lista de funcoes igual a [load] (sem scan).'
  - id: REQ-02
    statement: 'incremental_update reenfileira arquivos javascript/typescript/tsx quando a metadata js_identity_version diverge da versao do parser.'
    criteria:
      - id: C-02
        statement: 'Com o fix, o teste novo passa: apos incremental_update as funcoes do grafo sao [load, scan].'
      - id: C-03
        statement: 'O retorno desse update traz identity_rebuild: True e files_updated maior ou igual a 1.'
      - id: C-04
        statement: 'Grafo sem a metadata da identidade JS (construido por versao anterior) e tratado como divergente.'
      - id: C-05
        statement: 'Grafo sem nos JS/TS/TSX nao entra em identity rebuild (mesmo comportamento do precedente csharp).'
  - id: REQ-03
    statement: 'A versao da identidade JS e gravada por full_build e pelo update que conclui o reparsing.'
    criteria:
      - id: C-06
        statement: 'Apos full_build a metadata js_identity_version vale a versao constante do parser.'
      - id: C-07
        statement: 'Apos o update de migracao a metadata gravada e igual a constante, e um segundo update com nenhum arquivo alterado retorna files_updated 0 sem a chave identity_rebuild.'
  - id: REQ-04
    statement: 'Arquivo JS/TS que falha no reparsing de migracao fica guardado para retentativa (padrao nested_scope).'
    criteria:
      - id: C-08
        statement: 'Um arquivo da fila de identidade que falha no reparsing permanece na pendencia depois do update.'
      - id: C-09
        statement: 'No update seguinte, o arquivo pendente e reparsado e, ao ter exito, sai da pendencia.'
  - id: REQ-05
    statement: 'Os mecanismos vizinhos (csharp, cpp, nested_scope) continuam intactos.'
    criteria:
      - id: C-10
        statement: 'pytest tests/test_incremental.py tests/test_identity_retry.py tests/test_cpp_overload_identity.py e o teste novo: todas as sessoes passam, sem skips novos.'
  - id: REQ-06
    statement: 'doctor avisa quando o grafo e anterior a identidade JS do parser.'
    criteria:
      - id: C-11
        statement: 'doctor em grafo com nos JS e metadata da identidade JS divergente emite um aviso citando code-review-graph update.'
      - id: C-12
        statement: 'doctor em grafo com a metadata da identidade JS atualizada nao emite esse aviso.'
      - id: C-13
        statement: 'O aviso de identidade JS, sozinho, deixa o doctor com saida de exit 0.'
  - id: REQ-07
    statement: 'O comportamento novo esta declarado ao usuario.'
    criteria:
      - id: C-14
        statement: 'CHANGELOG.md em Unreleased registra que o primeiro update reparseia os arquivos JS/TS/TSX uma vez e o custo one-time.'
plan:
  - 'A-01: escrever o teste de integracao e rodar RED (prova antes, R2)'
  - 'A-02: constante + metadata + fila de reparsing em incremental.py (passo pequeno, com rede dos testes vizinhos, R1)'
  - 'A-03: gravacao da versao, pendencias de falha, flag identity_rebuild; teste novo GREEN'
  - 'A-04: testes complementares (sem nos JS, idempotencia do 2o update, falha retentada, full_build grava) + suite vizinha'
  - 'A-05: aviso no doctor + teste'
  - 'A-06: CHANGELOG Unreleased + suite final'
tasks:
  - id: A-01
    action: 'Criar tests/test_js_identity_version.py com o teste de integracao "grafo antigo + update traz a funcao nova". Fixture: pasta temporaria criada pelo teste (tmp_path), arquivo com a linha do issue export const scan = Effect.fn("scan")(function* () { return load(); }) mais o arquivo que define load; full_build com o parser atual; simular o grafo antigo removendo os nos da feature (scan) e zerando a metadata com a chave literal "js_identity_version" (sem importar constante nova, para o RED ser de comportamento e nao de ImportError); chamar incremental_update; ler as funcoes do grafo. Rodar o teste e registrar a saida RED.'
    covers: [REQ-01]
    done_when: [C-01]
    depends_on: []
    evidence_requirements:
      - id: ER-01
        proves: [C-01]
        method: command
        procedure: 'python -B -m pytest tests/test_js_identity_version.py -q  -> exit 1, com o teste de integracao reprovando por as funcoes serem [load] em vez de [load, scan]; guardar a saida literal (numero de falhas) para o recibo.'
        expectation:
          kind: command_exit
          expected_exit_code: 1
  - id: A-02
    action: 'Em code_review_graph/incremental.py, ao lado das constantes l.159-174, criar JS_IDENTITY_VERSION = "1" e _JS_IDENTITY_METADATA_KEY = "js_identity_version". Em incremental_update, no ponto onde csharp_upgrade e calculado (l.3248), calcular js_upgrade = metadata divergente AND store tem nos das linguagens javascript, typescript ou tsx; se verdadeiro, adicionar a essas filas os DISTINCT file_path de nodes com essas linguagens que estao dentro de repo_root, no mesmo ponto em que pending_csharp entra no conjunto a reparsar. Nao alterar as filas de csharp, cpp ou nested_scope.'
    covers: [REQ-02]
    done_when: [C-02, C-03, C-04]
    depends_on: [A-01]
    evidence_requirements:
      - id: ER-02
        proves: [C-02, C-03, C-04]
        method: command
        procedure: 'python -B -m pytest tests/test_js_identity_version.py -q  -> exit 0 (o teste de A-01 fica GREEN; se falhar por files_updated 0, a fila nao foi ligada ao conjunto reparsado: interrogar antes de ajustar).'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-03
    action: 'Gravar a versao e cuidar das falhas: em full_build, ao lado de l.3105-3109, store.set_metadata(_JS_IDENTITY_METADATA_KEY, JS_IDENTITY_VERSION). No fim de incremental_update, ao lado de l.3594-3602, gravar a pendencia JS com os arquivos da fila que estao em errors (chave propria, no padrao _load_pending_paths), gravar a versao quando js_upgrade ou pendencia existir, e carregar a pendencia no inicio da funcao. Em l.3705, emitir identity_rebuild: True quando csharp_upgrade OU js_upgrade.'
    covers: [REQ-03, REQ-04]
    done_when: [C-06, C-07, C-08]
    depends_on: [A-02]
    evidence_requirements:
      - id: ER-03
        proves: [C-06, C-07, C-08]
        method: command
        procedure: 'python -B -m pytest tests/test_js_identity_version.py -q  -> exit 0 com os testes de A-04 que ja cobrem full_build grava, 2o update sem identity_rebuild e falha retentada.'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-04
    action: 'Acrescentar em tests/test_js_identity_version.py: (a) grafo so com arquivo Python e metadata ausente -> sem identity_rebuild e files_updated 0; (b) segundo update logo apos o de migracao -> files_updated 0 e sem a chave identity_rebuild; (c) arquivo TS que falha no parse durante a migracao permanece pendente e e retentado no update seguinte; (d) full_build grava a metadata. Um teste roda build/update reais pela CLI ou pela API num repositorio fixture criado dentro da pasta temporaria do teste, nunca em repositorio alheio.'
    covers: [REQ-02, REQ-03, REQ-04, REQ-05]
    done_when: [C-05, C-07, C-08, C-09, C-10]
    depends_on: [A-03]
    evidence_requirements:
      - id: ER-04
        proves: [C-05, C-07, C-08, C-09]
        method: command
        procedure: 'python -B -m pytest tests/test_js_identity_version.py -q  -> exit 0, 5 ou mais testes passed, 0 failed.'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-05
        proves: [C-10]
        method: command
        procedure: 'python -B -m pytest tests/test_incremental.py tests/test_identity_retry.py tests/test_cpp_overload_identity.py -q  -> exit 0 com as mesmas contagens de passed e skipped do baseline rodado antes do A-01 (registrar as duas contagens).'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-05
    action: 'Em code_review_graph/doctor.py, dentro de check_graph (l.535), emitir um Finding de aviso quando o grafo tem nos javascript/typescript/tsx e a metadata js_identity_version difere de JS_IDENTITY_VERSION, com a acao code-review-graph update e a nota de custo one-time. Se check_graph nao conseguir ler a metadata sem mudar o contrato do doctor, parar e devolver a decisao a sessao (nao forcar). Teste em tests/test_doctor.py ou no arquivo de teste do doctor ja existente, seguindo o padrao de Findings de la.'
    covers: [REQ-06]
    done_when: [C-11, C-12, C-13]
    depends_on: [A-03]
    evidence_requirements:
      - id: ER-06
        proves: [C-11, C-12, C-13]
        method: command
        procedure: 'python -B -m pytest tests/ -q -k doctor  -> exit 0, incluindo o teste novo (grafo antigo avisa; grafo atualizado nao avisa).'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-06
    action: 'Registrar em CHANGELOG.md (Unreleased) a entrada: update reparseia arquivos JS/TS/TSX de grafos construidos antes desta versao, uma vez; e em docs/FEATURES.md se a secao Unreleased de la ainda citar o build completo como unica rota, atualizar para update. Rodar a suite final.'
    covers: [REQ-07]
    done_when: [C-14]
    depends_on: [A-04, A-05]
    evidence_requirements:
      - id: ER-07
        proves: [C-14]
        method: command
        procedure: 'git -C C:/CodexProjetos/code-review-graph diff --stat -- CHANGELOG.md docs/FEATURES.md  -> os dois arquivos (ou so CHANGELOG.md se FEATURES nao precisar) aparecem no diff.'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-08
        proves: [C-14]
        method: command
        procedure: 'python -B -m pytest tests/test_incremental.py tests/test_identity_retry.py tests/test_cpp_overload_identity.py tests/test_js_identity_version.py -q  -> exit 0.'
        expectation:
          kind: command_exit
          expected_exit_code: 0
closure_gates:
  - 'RED de A-01 guardado literal (funcoes [load]) antes do primeiro toque em incremental.py; GREEN depois, com as contagens before/after no recibo'
  - 'suite vizinha (incremental, identity_retry, cpp_overload_identity) com as mesmas contagens de passed/skipped do baseline'
  - 'issue ISSUE-LOCAL-0011 atualizada (prova RED/GREEN na tabela) e fechada so pela sessao, com o custo one-time do primeiro update declarado'
  - 'commit e push: decisao da sessao; este Trilho nao commita'
risks:
  - 'Primeiro update depois do fix reparseia todos os JS/TS/TSX do grafo (custo one-time em repos grandes): aceitavel e declarado no resultado, no CHANGELOG e no aviso do doctor'
  - 'nested_scope, csharp e cpp mexem na mesma funcao e nas mesmas chaves de retorno: mitigacao = nao reutilizar as filas deles, chave e pendencia proprias, suite vizinha como rede a cada passo'
  - 'O teste RED pode falhar por ImportError da constante nova em vez de por comportamento: mitigacao = A-01 usa a chave literal e so importa a constante a partir de A-04'
  - 'A simulacao do grafo antigo (nos removidos a mao) pode nao representar um grafo real de versao anterior: mitigacao = um teste roda build e update reais em fixture propria; a prova inter-versao real com binarios dex.3/dex.4 ja consta no issue'
  - 'doctor abrir o banco pode ter efeito colateral em grafo em uso: mitigacao = so leitura, mesma via que check_graph ja usa'
uncertainties:
  - 'A-05 (doctor): nao verifiquei se check_graph le a metadata do grafo sem abrir o banco por caminho que mude o contrato do doctor; se nao ler, A-05 e cortada e estacionada com quando, sem bloquear A-01 a A-04'
  - 'A lista exata das linguagens da fila (javascript, typescript, tsx) segue _JS_FAMILY de refactor.py e uncertainty.py; se a sessao quiser incluir vue/svelte, a decisao e dela e cabe em uma linha'
  - 'Valor inicial da versao ("1") e nome do teste (tests/test_js_identity_version.py) sao escolha do desenho, coerentes com os vizinhos; a sessao pode renomear sem mudar o desenho'
  - 'Baseline de passed/skipped da suite vizinha nao foi medido no desenho: a sessao mede antes do A-01'
gates:
  - 'spt_validate retorna valid=true e contract_version=3 antes de goal_start.'
validation:
  - 'node C:/CodexProjetos/dex-PPIRTV/spt-kit/preflight.mjs .agents/PLAN-TASKS/2026-12-08-identity-js-update-0011.md -> achados=0'
  - 'python -B -m pytest tests/test_js_identity_version.py -q  (RED antes do fix, GREEN depois)'
  - 'python -B -m pytest tests/test_incremental.py tests/test_identity_retry.py tests/test_cpp_overload_identity.py tests/test_js_identity_version.py -q'
execution_prompt: |
  /GOAL Executar o Trilho .agents/PLAN-TASKS/2026-12-08-identity-js-update-0011.md no workspace C:/CodexProjetos/code-review-graph, na ordem A-01 a A-06. Antes do A-01 rodar e anotar o baseline da suite vizinha (tests/test_incremental.py, tests/test_identity_retry.py, tests/test_cpp_overload_identity.py). A-01 termina so com o RED literal guardado; nenhum toque em incremental.py antes disso. Cada passo de codigo roda a suite vizinha antes de avancar. Em duvida de design do mecanismo, interrogar oraculo-solid; em duvida de stdlib, mentor-documental-python; a sessao convoca. Se A-05 nao couber sem mudar o contrato do doctor, cortar e estacionar com quando. Nao commitar sem palavra do dono. Entregar com recibo: saida RED, saida GREEN, contagens before/after da suite vizinha e o custo do primeiro update declarado.
---
