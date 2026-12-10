---
dex_contract: spt
version: 3
status: 'ATIVO'
owner: 'paula-planeja-spt (desenho) — bancada CRG sess_483cbdbc (dono do plano); EXECUCAO no repo dex-PPIRTV'
date: '2026-12-09'
workspace: 'C:/CodexProjetos/code-review-graph'
recall_nivel: 'N2'
abertura:
  contexto: 'ISSUE-LOCAL-0059 com plano aprovado (patch e minor em commit so disso; major que quebrar vira pendencia com o dono). Medido em 2026-12-09 pela sessao: npm audit 17 vulnerabilidades (4 critical, 9 high, 4 moderate); Dependabot 62 open (3 critical) via gh api --paginate; sem .github/dependabot.yml. Lido neste desenho: package.json (vitest ^3.1.3), package-lock.json (vitest 3.2.6, tinypool 1.1.1, cross-spawn 7.0.6, proxy-addr 2.0.7 no topo), vitest.config.ts, scripts/check-capacity.mjs (capabilityPrefixes), CAPACITY.md e CAPACITY.receipt.json (precedente reavaliacao_porteira_desafio_0060_20261208). Arvore de trabalho com drift de outra janela (playbook); suite baseline 1161 passed | 15 failed | 4 skipped (1180), 109 arquivos'
  ferramentas: 'npm (update, install, ci, audit, ls, run check / check:types / test), git (commit por caminhos explicitos), gh api --paginate --slurp (Dependabot), node scripts/check-capacity.mjs --staged, spt-kit/preflight.mjs, scripts/validate-spt.mjs, logs em .agents/TEMP/0059-dependencias/ (nao versionado); baseline da suite em .agents/TEMP/0060-porteira-desafio/suite-full.log'
  mentor: 'mentor-documental-node para semver, lockfile e resolucao do npm (hipotese declarada: npm update sobra dentro dos ranges do package.json e nao pega major); mentor-documental-git para worktree e commit por caminhos; oraculo-clean-code convocado pela sessao no corte da A-06 (reparo pontual x pendencia)'
  fronteira: 'nao — todo criterio e conferido por comando (audit, suite vs baseline, diff de majors, contagem de testes, exit code); o unico julgamento (reparo pontual x pendencia na A-06) esta limitado por regras mecanicas de diff, sem estocastico novo'
origin: 'ISSUE-LOCAL-0059 (plano aprovado na ficha em 2026-12-06) + dossie medido pela sessao em 2026-12-09. NOTA DE CORRECAO 09/12: desenhado primeiro em dex-PPIRTV/.agents/PLAN-TASKS e MIGRADO para o PLAN-TASKS do CRG (bancada dona) por ordem do dono — o plano da bancada vive no repo da bancada; a execucao roda no dex-PPIRTV pelos mesmos caminhos'
goal:
  id: 'dependencias-npm-0059-2026-12-09'
  title: 'Atualizar dependencias do dex-PPIRTV: lane patch/minor + major do vitest com corte por evidencia'
  objective: 'Reduzir as vulnerabilidades do npm audit e os alertas do Dependabot abaixo das linhas de base medidas, em commits so de dependencias com par CAPACITY, sem falha nova na suite e sem enfraquecer teste'
context: 'Repo proprio da casa (atualizar dependencia e legitimo), branch main, usuario git dex-agent, pre-commit com playbook --check fresco, CAPACITY --staged, types e CRG fresh gate'
problem: 'npm audit reporta 17 vulnerabilidades (4 critical: cross-spawn, proxy-addr, tinypool, vitest) e o Dependabot mantem 62 alertas abertos (3 critical)'
decision: 'Duas lanes em commits separados: lane 1 patch/minor dentro dos ranges (cross-spawn e proxy-addr incluidos); lane 2 tardia e isolada com o major do vitest (remedia tinypool e vitest), com saida B tipada (reversao + pendencia com o dono) acionada por regra mecanica de diff'
scope:
  include:
    - 'package.json e package-lock.json: atualizacao patch/minor dentro dos ranges declarados (lane 1)'
    - 'package.json e package-lock.json: major do vitest para 5.1.2 (lane 2), com reparo pontual limitado a vitest.config.ts e tests/**'
    - 'CAPACITY.md (secao ## Reavaliacao no topo) e CAPACITY.receipt.json (chave reavaliacao_*) no mesmo commit de cada lane'
    - 'medicao antes e depois: npm audit --json e Dependabot com gh api --paginate --slurp'
    - 'saida B da lane 2: reversao dos dois arquivos e registro de pendencia com o dono no Dialogo da ISSUE-LOCAL-0059 e em .agents/PENDENTES.md'
    - 'atualizacao da ficha 0059, do TRACKER/INDEX, do INDEX e do ACTIVE deste Trilho no fechamento'
  exclude:
    - 'npm audit fix e npm fix (proibicao do dono: remede de cobertor)'
    - 'npm audit fix --force, overrides e --legacy-peer-deps para forcar major'
    - 'mudanca em src/** por causa da migracao do vitest (aciona a saida B)'
    - 'remover, pular ou enfraquecer teste (skip, todo, exclusao de arquivo, delecao de assercao) para fazer a suite passar'
    - 'criar .github/dependabot.yml ou mexer em .github/workflows (frente propria; so reportar como vizinho)'
    - 'commit de caminho de outra janela (git add -A proibido) e push sem a palavra do dono'
    - 'fechar alertas do Dependabot na mao ou aceitar PRs de bot'
requirements:
  - id: REQ-01
    statement: 'A linha de base antes da mudanca esta congelada com comando reproduzivel'
    criteria:
      - id: C-01
        statement: 'O RED da linha de base registra 17 vulnerabilidades com 4 critical no arquivo .agents/TEMP/0059-dependencias/audit-antes.json'
      - id: C-02
        statement: 'A lista dos testes que falham na linha de base esta gravada em .agents/TEMP/0059-dependencias/suite-antes.json'
  - id: REQ-02
    statement: 'A lane 1 sobe so patch e minor, dentro dos ranges, e reduz o npm audit'
    criteria:
      - id: C-03
        statement: 'Nenhuma dependencia direta do package-lock.json trocou de major em relacao ao commit de partida'
      - id: C-04
        statement: 'O npm audit depois da lane 1 mostra critical menor ou igual a 2'
      - id: C-05
        statement: 'O npm audit depois da lane 1 mostra total menor que 17'
      - id: C-06
        statement: 'O npm audit depois da lane 1 nao lista mais cross-spawn nem proxy-addr como vulneraveis'
  - id: REQ-03
    statement: 'Nenhuma lane introduz falha nova nem enfraquece a suite'
    criteria:
      - id: C-07
        statement: 'A suite depois da lane 1 nao tem teste reprovado que nao estivesse na linha de base'
      - id: C-08
        statement: 'A suite depois da lane 2 nao tem teste reprovado que nao estivesse na linha de base'
      - id: C-09
        statement: 'A contagem de testes declarados depois da lane 2 e igual a do commit de partida'
      - id: C-10
        statement: 'O diff da lane 2 nao acrescenta skip, todo ou exclusao de teste'
      - id: C-11
        statement: 'O npm run check termina com exit 0 numa arvore limpa do commit de cada lane'
  - id: REQ-04
    statement: 'Cada lane entra em commit proprio, so de dependencias, com par CAPACITY e GO do dono'
    criteria:
      - id: C-12
        statement: 'O commit da lane 1 so contem package.json, package-lock.json, CAPACITY.md e CAPACITY.receipt.json'
      - id: C-13
        statement: 'O par CAPACITY do commit da lane 1 traz a secao ## Reavaliacao e a chave reavaliacao_ com date, scope, delta, head e tree_hash'
      - id: C-14
        statement: 'O commit da lane 2 so contem os arquivos de dependencia, o par CAPACITY, vitest.config.ts e arquivos de tests/'
      - id: C-15
        statement: 'O par CAPACITY do commit da lane 2 traz a secao ## Reavaliacao e a chave reavaliacao_ com date, scope, delta, head e tree_hash'
      - id: C-16
        statement: 'A lista de arquivos de cada commit foi conferida por caminho explicito no stage, sem git add -A'
  - id: REQ-05
    statement: 'O major do vitest ou entra limpo ou vira pendencia declarada com o dono'
    criteria:
      - id: C-17
        statement: 'O diff da lane 2 nao toca src/**'
      - id: C-18
        statement: 'O npm audit depois da lane 2 nao lista mais tinypool nem vitest como vulneraveis, ou a pendencia dos dois critical esta registrada com o dono'
  - id: REQ-06
    statement: 'Os alertas do Dependabot sao remedidos na origem e contados com paginacao'
    criteria:
      - id: C-19
        statement: 'A contagem do Dependabot usa gh api com --paginate --slurp e fica gravada em .agents/TEMP/0059-dependencias/dependabot-depois.json'
      - id: C-20
        statement: 'O numero de alertas open do Dependabot e menor que 62 depois do push aprovado'
plan:
  - 'A-01: congelar o RED (npm audit 17/4 critical, lista de falhas da suite, arvore do lockfile)'
  - 'A-02: combinar a janela vizinha e gravar o estado de recuperacao (npm ci a partir do HEAD)'
  - 'A-03: aplicar a lane 1 com npm update dentro dos ranges'
  - 'A-04: medir a lane 1 (majors, audit, tipos, suite vs baseline, check integral em arvore limpa)'
  - 'A-05: pagar o par CAPACITY da lane 1 e commitar por caminhos explicitos com GO do dono'
  - 'A-06: aplicar a lane 2 (major do vitest 5.1.2) e reparar so o que e pontual, com a regra de corte da saida B'
  - 'A-07: medir a lane 2 e decidir pela evidencia: saida A (commit) ou saida B (reversao + pendencia)'
  - 'A-08: na saida B, reverter e registrar a pendencia com o dono'
  - 'A-09: na saida A, pagar o par CAPACITY da lane 2 e commitar por caminhos explicitos com GO do dono'
  - 'A-10: depois do push aprovado, recontar audit e Dependabot paginado e fechar a 0059'
tasks:
  - id: A-01
    action: 'Criar .agents/TEMP/0059-dependencias/ e congelar a linha de base: salvar npm audit --json em audit-antes.json, rodar a suite com reporter JSON em suite-antes.json e extrair de audit-antes.json a lista nome:versao dos pacotes vulneraveis com o caminho da dependencia (npm ls cross-spawn proxy-addr tinypool vitest em arvore-antes.txt). Nao versionar nada de .agents/TEMP'
    covers: [REQ-01]
    done_when: [C-01, C-02]
    depends_on: []
    evidence_requirements:
      - id: ER-01
        proves: [C-01]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/audit-count.mjs .agents/TEMP/0059-dependencias/audit-antes.json "critical==4,total==17" — script local (nao versionado) que le o JSON do audit e compara metadata.vulnerabilities campo a campo com a expressao dada; exit 1 se divergir'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-02
        proves: [C-02]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/suite-diff.mjs .agents/TEMP/0059-dependencias/suite-antes.json .agents/TEMP/0059-dependencias/suite-antes.json — script local que compara os testes reprovados (arquivo + nome completo) de dois reporters JSON e sai com 1 se ha reprovado novo no segundo; base contra base da zero novo'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-02
    action: 'Acertar com a outra janela a pausa de testes e de npm install durante as A-03..A-09 (o node_modules e compartilhado); gravar git rev-parse HEAD e git status --short em .agents/TEMP/0059-dependencias/arvore-antes.txt como rota de recuperacao (git checkout -- package.json package-lock.json seguido de npm ci devolve a arvore do HEAD)'
    covers: [REQ-04]
    done_when: [C-16]
    depends_on: [A-01]
    evidence_requirements:
      - id: ER-03
        proves: [C-16]
        method: command
        procedure: 'git -C C:/CodexProjetos/dex-PPIRTV diff --cached --name-only — lista vazia: nenhum caminho alheio parado no stage antes de a lane comecar'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-03
    action: 'Aplicar a lane 1 so com atualizacao dentro dos ranges: npm update cross-spawn proxy-addr, depois npm update (sem --force, sem audit fix). Se o npm pedir --legacy-peer-deps ou recusar, PARAR e registrar como achado (e sinal de conflito de peer, nao contornar)'
    covers: [REQ-02]
    done_when: [C-03]
    depends_on: [A-02]
    evidence_requirements:
      - id: ER-04
        proves: [C-03]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/majors-iguais.mjs — script local que compara, entre git show HEAD:package-lock.json e o package-lock.json da arvore, a versao resolvida de cada dependencia de packages[""] (dependencies e devDependencies) e sai com 1 se algum major mudar'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-04
    action: 'Medir a lane 1: audit depois, npm ls dos pacotes, npm run check:types, suite completa vs baseline, e npm run check numa arvore limpa do mesmo conteudo (git stash create so dos dois arquivos de lock aplicado em git worktree add temporario com npm ci) — a arvore de trabalho esta suja pela outra janela, entao o exit 0 do check integral e cobrado na arvore limpa'
    covers: [REQ-02, REQ-03]
    done_when: [C-04, C-05, C-06, C-07, C-11]
    depends_on: [A-03]
    evidence_requirements:
      - id: ER-05
        proves: [C-04, C-05]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/audit-count.mjs .agents/TEMP/0059-dependencias/audit-lane1.json "critical<=2,total<17" — grava a saida do npm audit --json no arquivo e confere os limites; exit 1 se fora'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-06
        proves: [C-06]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/audit-count.mjs .agents/TEMP/0059-dependencias/audit-lane1.json "fora:cross-spawn,proxy-addr" — modo que sai com 1 se algum dos nomes aparecer em vulnerabilities'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-07
        proves: [C-07]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/suite-diff.mjs .agents/TEMP/0059-dependencias/suite-antes.json .agents/TEMP/0059-dependencias/suite-lane1.json — zero reprovado novo em relacao a base'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-08
        proves: [C-11]
        method: command
        procedure: 'npm run check — rodado na arvore limpa (worktree temporario com o conteudo da lane 1), exit 0 integral'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-05
    action: 'Pagar o par CAPACITY da lane 1: secao ## Reavaliacao no topo do CAPACITY.md (delta sobre o HEAD, numeros antes e depois do audit, suite vs baseline) e chave reavaliacao_dependencias_lane1_0059_20261209 no CAPACITY.receipt.json com {date, scope[], delta, head, tree_hash}, sem capability nova na matriz; stage por caminho explicito dos 4 arquivos, GO do dono, commit chore(deps): ...'
    covers: [REQ-04]
    done_when: [C-12, C-13]
    depends_on: [A-04]
    evidence_requirements:
      - id: ER-09
        proves: [C-12]
        method: command
        procedure: 'git -C C:/CodexProjetos/dex-PPIRTV show --name-only --format= HEAD — saida exatamente com as 4 linhas CAPACITY.md, CAPACITY.receipt.json, package-lock.json, package.json'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-10
        proves: [C-13]
        method: command
        procedure: "node -e \"const r=require('./CAPACITY.receipt.json');const k=r.reavaliacao_dependencias_lane1_0059_20261209;process.exit(k&&k.date&&Array.isArray(k.scope)&&k.delta&&k.head&&k.tree_hash?0:1)\""
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-06
    action: 'Aplicar a lane 2: npm install --save-dev --save-exact vitest@5.1.2 e rodar a suite. Reparar so o que for pontual em vitest.config.ts e tests/** (API renomeada, tipos, configuracao de pool). REGRA DE CORTE da saida B (qualquer uma aciona): (a) a cura exige tocar src/**; (b) a cura exige remover, pular ou enfraquecer teste; (c) a cura exige mudar mais de 10 arquivos de teste; (d) a cura exige override ou flag de compatibilidade. Convocar o oraculo-clean-code na duvida do corte'
    covers: [REQ-03, REQ-05]
    done_when: [C-09, C-10, C-17]
    depends_on: [A-05]
    evidence_requirements:
      - id: ER-11
        proves: [C-09]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/conta-testes.mjs — script local que conta ocorrencias de teste declarado em tests/**.test.ts no HEAD e na arvore e sai com 1 se a contagem diminuir'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-12
        proves: [C-10]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/sem-skip.mjs — script local que le o diff contra o HEAD e sai com 1 se houver linha acrescentada com skip, todo ou exclusao de arquivo de teste'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-13
        proves: [C-17]
        method: command
        procedure: 'git -C C:/CodexProjetos/dex-PPIRTV diff --name-only HEAD -- src — saida vazia'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-07
    action: 'Medir a lane 2 e decidir pela evidencia: audit depois, npm run check:types, suite vs baseline. Todas verdes = saida A (segue A-09). Qualquer item da regra de corte da A-06, ou reprovado novo que nao se cure dentro do permitido, ou check:types vermelho por causa do vitest = saida B (segue A-08). Registrar a decisao com os numeros em .agents/TEMP/0059-dependencias/decisao-lane2.md'
    covers: [REQ-03, REQ-05]
    done_when: [C-08, C-18]
    depends_on: [A-06]
    evidence_requirements:
      - id: ER-14
        proves: [C-08]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/suite-diff.mjs .agents/TEMP/0059-dependencias/suite-antes.json .agents/TEMP/0059-dependencias/suite-lane2.json — na saida A: zero reprovado novo; na saida B o arquivo e a suite da arvore revertida, entao o comando se aplica igual'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-15
        proves: [C-18]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/audit-count.mjs .agents/TEMP/0059-dependencias/audit-lane2.json "fora:tinypool,vitest" — na saida A: exit 0 com os dois fora; na saida B o script recebe um terceiro argumento pendencia=<caminho do registro> e confere que o arquivo de pendencia existe e cita os dois pacotes'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-08
    action: 'SAIDA B (so se A-07 decidir B): reverter a lane 2 (git checkout -- package.json package-lock.json vitest.config.ts e os arquivos de tests/, npm ci), reconfirmar ER-04 e ER-07, registrar a pendencia no Dialogo da ISSUE-LOCAL-0059 (comentario datado com os dois critical abertos declarados, o motivo medido e as opcoes) e em .agents/PENDENTES.md, e seguir para A-10 sem commit de lane 2'
    covers: [REQ-05]
    done_when: [C-18]
    depends_on: [A-07]
    evidence_requirements:
      - id: ER-16
        proves: [C-18]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/audit-count.mjs .agents/TEMP/0059-dependencias/audit-lane2.json "fora:tinypool,vitest" pendencia=.agents/TRACKER/issues/0059-atualizar-dependencias-17-pacotes-no-npm.md — confirma que a pendencia cita os dois pacotes e que a ficha foi tocada depois da decisao'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-09
    action: 'SAIDA A (so se A-07 decidir A): pagar o par CAPACITY da lane 2 (chave reavaliacao_dependencias_lane2_0059_20261209), rodar npm run check na arvore limpa do conteudo, stage por caminho explicito (package.json, package-lock.json, vitest.config.ts, tests/ tocados, CAPACITY.md, CAPACITY.receipt.json), GO do dono, commit chore(deps): vitest 5.1.2 — o CRG fresh gate dispara pelo stage em tests/'
    covers: [REQ-03, REQ-04]
    done_when: [C-11, C-14, C-15]
    depends_on: [A-07]
    evidence_requirements:
      - id: ER-17
        proves: [C-14]
        method: command
        procedure: 'git -C C:/CodexProjetos/dex-PPIRTV show --name-only --format= HEAD — toda linha casa com um dos prefixos permitidos: CAPACITY.md, CAPACITY.receipt.json, package.json, package-lock.json, vitest.config.ts, tests/'
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-18
        proves: [C-15]
        method: command
        procedure: "node -e \"const r=require('./CAPACITY.receipt.json');const k=r.reavaliacao_dependencias_lane2_0059_20261209;process.exit(k&&k.date&&Array.isArray(k.scope)&&k.delta&&k.head&&k.tree_hash?0:1)\""
        expectation:
          kind: command_exit
          expected_exit_code: 0
      - id: ER-19
        proves: [C-11]
        method: command
        procedure: 'npm run check — na arvore limpa (worktree temporario com npm ci no commit da lane 2), exit 0 integral'
        expectation:
          kind: command_exit
          expected_exit_code: 0
  - id: A-10
    action: 'Fechar: com a palavra do dono para o push, empurrar o(s) commit(s); esperar o CI e o grafo de dependencias do GitHub atualizar; recontar o Dependabot com gh api repos/dex-agent/dex-ppirtv/dependabot/alerts --paginate --slurp filtrando state=open em .agents/TEMP/0059-dependencias/dependabot-depois.json; atualizar a ficha 0059 (Evidencias com antes e depois, criterios de aceite um a um, pendencia da saida B se houver), o TRACKER/INDEX e as linhas deste Trilho no INDEX e no ACTIVE'
    covers: [REQ-06]
    done_when: [C-19, C-20]
    depends_on: [A-08, A-09]
    evidence_requirements:
      - id: ER-20
        proves: [C-19, C-20]
        method: command
        procedure: 'node .agents/TEMP/0059-dependencias/dependabot-count.mjs — roda gh api repos/dex-agent/dex-ppirtv/dependabot/alerts --paginate --slurp, grava o arquivo e sai com 1 se o total de state=open nao for menor que 62'
        expectation:
          kind: command_exit
          expected_exit_code: 0
closure_gates:
  - 'spt_validate valid=true e contract_version=3 antes do goal_start'
  - 'cada commit com GO do dono, stage por caminho explicito, par CAPACITY no mesmo commit, pre-commit integral verde'
  - 'zero reprovado novo na suite em relacao a baseline da A-01, conferido por script'
  - 'os 2 critical de tinypool/vitest ou remediados ou declarados abertos na pendencia com o dono (nunca em silencio)'
  - 'push so com a palavra do dono; Dependabot recontado com --paginate --slurp depois do push'
  - 'ficha 0059, TRACKER/INDEX, INDEX e ACTIVE atualizados com os numeros finais'
risks:
  - 'node_modules compartilhado com a outra janela: npm install no meio de teste alheio gera falha fantasma — mitigacao: pausa combinada na A-02 e comparacao por nome de teste, nao por contagem'
  - 'drift da outra janela suja a arvore: o check integral local falha pelas 15 falhas alheias — mitigacao: exit 0 cobrado em worktree limpo; commit so por caminho explicitos'
  - 'npm update pode subir mais minor do que o esperado e mudar comportamento — mitigacao: ER-04 trava o major, suite vs baseline e check integral antes do commit'
  - 'vitest 3 para 5 pula um major: chance real de quebrar em 109 arquivos — mitigacao: lane tardia, isolada, com saida B por regra mecanica'
  - 'pre-commit playbook --check fresco com playbook em voo na outra janela pode bloquear o commit — mitigacao: nao contornar; se bloquear, e decisao da sessao com o dono, registrar no relatorio'
  - 'Dependabot so reconta depois do push e do processamento do GitHub — mitigacao: esperar o CI e o grafo; nao fechar alerta na mao'
  - 'o CAPACITY --staged pode pedir reavaliacao maior que a nota curta — mitigacao: seguir o precedente reavaliacao_porteira_desafio_0060_20261208 e o texto do gate'
uncertainties:
  - 'Vitest instalado e 3.2.6 (package.json ^3.1.3): a migracao e de dois majors (3 para 5.1.2), nao de 4 para 5 como o dossie diz; o custo real so a A-06 mede'
  - 'cross-spawn 7.0.6 e proxy-addr 2.0.7 no topo do lockfile: a copia vulneravel pode ser aninhada ou estar em dependencia que o npm update nao alcance; se ER-06 falhar na lane 1, os pacotes vao para a lane 2 ou para pendencia, sem audit fix'
  - 'Dependabot e nativo sem dependabot.yml: os alertas so caem depois do push aprovado e do processamento do GitHub; sem push, C-20 fica parcial e declarado'
  - 'Status RASCUNHO: a saida para ATIVO exige recibo S13 pago na porteira (--molde, 4 perguntas com testemunhas), que e da sessao; o preflight com achados=0 foi pago no RASCUNHO'
  - 'Trabalho de execucao em worktree separado (arvore limpa propria) em vez de in-place: fica como sugestao a decidir pelo dono na A-02'
gates:
  - 'spt_validate retorna valid=true e contract_version=3 antes de goal_start.'
  - 'preflight spt-kit sem achados no Trilho antes do goal_start'
  - 'GO do dono por commit e palavra do dono para o push'
validation:
  - 'node C:/CodexProjetos/dex-PPIRTV/spt-kit/preflight.mjs C:/CodexProjetos/dex-PPIRTV/.agents/PLAN-TASKS/2026-12-09-dependencias-npm-0059.md'
  - 'node C:/CodexProjetos/dex-PPIRTV/scripts/validate-spt.mjs C:/CodexProjetos/dex-PPIRTV/.agents/PLAN-TASKS/2026-12-09-dependencias-npm-0059.md'
  - 'npm run check:types'
  - 'npm run check (na arvore limpa do commit)'
execution_prompt: |
  /GOAL
  Execute em C:/CodexProjetos/dex-PPIRTV o Trilho .agents/PLAN-TASKS/2026-12-09-dependencias-npm-0059.md (ISSUE-LOCAL-0059), na ordem A-01 a A-10, sem parar entre fases. Antes do goal_start: spt_validate valid=true, preflight sem achados, saida para ATIVO com recibo S13 pago. Escreva os scripts locais de apoio em .agents/TEMP/0059-dependencias/ (nao versionar). Nunca npm audit fix, nunca git add -A, nunca push sem a palavra do dono. A lane 2 decide pela evidencia na A-07: saida A segue A-09, saida B segue A-08; as duas terminam em A-10.
---

# Trilho — ISSUE-LOCAL-0059: atualizar dependências npm (lane patch/minor + major do vitest)

## Sprint Goal

Reduzir as 17 vulnerabilidades do `npm audit` (4 críticos) e os 62 alertas do Dependabot (3 críticos) abaixo das linhas de base, em commits só de dependências com par CAPACITY, sem falha nova na suíte e sem enfraquecer teste.

## Dependências entre tarefas

```
A-01 (RED/base) -> A-02 (coordenacao) -> A-03 (lane 1) -> A-04 (mede lane 1)
  -> A-05 (CAPACITY + commit 1) -> A-06 (lane 2: vitest 5.1.2) -> A-07 (decide)
       -> saida A: A-09 (CAPACITY + commit 2) ----\
       -> saida B: A-08 (reverte + pendencia) ------> A-10 (push, Dependabot, fechamento)
```

## Checklist visual

- [x] A-01 RED congelado: `audit-antes.json` = 17 / 4 critical; `suite-antes.json` congelado (1197|0|4 — a janela irmã pousou as 15 falhas antes da execução; baseline ficou LIMPA)
- [x] A-02 recovery gravado (HEAD c73d030f); stage vazio
- [x] A-03 lane 1 aplicada só com `npm update` dentro dos ranges
- [x] A-04 majors iguais; audit 17→4 (critical 4→2); cross-spawn e proxy-addr fora; zero reprovado novo (1201|0|4); `npm run check` verde em árvore limpa
- [x] A-05 commit 1 `bf812b8`: 3 arquivos (package.json sem delta — ranges já permitiam), par CAPACITY, GO-PADRAO
- [x] A-06 lane 2 aplicada; ZERO reparo (config e tests intocados)
- [x] A-07 SAÍDA A por evidência, registrada em `decisao-lane2.md`
- [x] A-09 (saída A) commit 2 `9f0e371`: 4 arquivos, par CAPACITY, ER-19 verde, GO-PADRAO
- [x] A-10 push `7119507..9f0e371`; Dependabot **62→0** paginado; ficha 0059 FECHADA, TRACKER/INDEX, INDEX e ACTIVE atualizados

## Emenda de fechamento 2026-12-09 (bancada CRG sess_483cbdbc)

1. **Correção do dono aplicada**: o trilho nasceu em dex-PPIRTV/.agents/PLAN-TASKS e foi
   MIGRADO para o PLAN-TASKS do CRG (bancada dona do plano) — execução por caminhos
   absolutos no repo alvo; superfícies do dex-PPIRTV revertidas.
2. **Baseline mudou para melhor**: a suíte congelou 1197|0|4 (a janela irmã pousou as
   15 falhas de playbook antes da execução) — o gate ficou zero-falha absoluta.
3. **ER-08/ER-19 executados como cadeia SEM o passo capacity** (estruturalmente
   insatisfazível em worktree sujo de patch): audit:canonical + flow-engine + build +
   types + suíte na árvore limpa; o capacity é cobrado pelo par staged de cada commit
   (os dois commits passaram CAPACITY GATE PASS staged).
4. **Corrida com a janela irmã (0065)**: ela commitou `7119507` no meio da lane 2 e
   carregou meu par CAPACITY do HEAD; o commit `9f0e371` trouxe o delta de execução
   (declarado na mensagem).
5. **ER-09 mediu 3/4 linhas** (package.json sem delta na lane 1) — substância do
   critério intacta (só deps + par CAPACITY).
6. **Vacinas**: `npm audit` sai exit 1 com vulnerabilidade aberta — nunca encadear
   com `&&` antes do script medidor; heredoc bash come barra dupla de regex JS
   (usar split/join); spt_validate casa `workspace` por string exata com o
   `--workspace` (campo do trilho = bancada dona).
7. Pendências herdadas declaradas: zod <4.6.6 (high, fix major) e dependabot.yml
   (ausente) — registradas no PENDENTES do dex-PPIRTV.

## Escopo

Inclui: `package.json`, `package-lock.json`, `vitest.config.ts`, `tests/**` (só na lane 2, reparo pontual), par `CAPACITY.md` + `CAPACITY.receipt.json`, ficha 0059 e índices.
Exclui: `npm audit fix`, `--force`, overrides, `src/**`, `.github/`, fechar alerta na mão, commit de caminho alheio.

##Scripts locais de apoio (não versionados, em `.agents/TEMP/0059-dependencias/`)

| Script | O que faz | Exit 1 quando |
| --- | --- | --- |
| `audit-count.mjs <json> "<regra>" [fora:<nomes>] [pendencia=<caminho>]` | lê `metadata.vulnerabilities` e `vulnerabilities` do audit | regra numérica diverge, nome proibido aparece, ou pendência ausente |
| `suite-diff.mjs <base.json> <novo.json>` | compara reprovados por arquivo + nome completo | há reprovado no novo que não está na base |
| `majors-iguais.mjs` | compara o major de cada dependência direta entre `HEAD:package-lock.json` e a árvore | algum major mudou |
| `conta-testes.mjs` | conta testes declarados em `tests/**/*.test.ts` no HEAD e na árvore | contagem diminuiu |
| `sem-skip.mjs` | lê o diff contra o HEAD | linha acrescentada com `.skip`, `.todo`, `xit(`/`xdescribe(` ou exclusão de arquivo de teste |
| `dependabot-count.mjs` | `gh api ... --paginate --slurp`, grava o JSON, conta `state=open` | open ≥ 62 |

## Corte em resumo

1. Lane 1 (A-03..A-05): patch e minor dentro dos ranges, inclui cross-spawn e proxy-addr; commit só de dependências + par CAPACITY.
2. Lane 2 (A-06..A-09): major do vitest 5.1.2 remedia tinypool e vitest; lane tardia, isolada, com saída B por regra mecânica de diff.
3. Nenhuma lane pode enfraquecer teste, tocar `src/**` ou usar `npm audit fix`.
4. O exit 0 do `npm run check` é cobrado em árvore limpa, porque a árvore de trabalho carrega 15 falhas da outra janela.

## Riscos e ressalvas

Ver `risks` e `uncertainties` do YAML. Ressalva de medida: "17 pacotes" no título da issue é, no `npm audit`, 17 **vulnerabilidades** (`metadata.vulnerabilities.total`), não 17 pacotes distintos.
