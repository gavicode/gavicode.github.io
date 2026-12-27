"""Textos do portfólio, em português e inglês. As páginas saem de tools/montar.py."""

LI = "https://www.linkedin.com/in/gabrielvsouza/"
GH = "https://github.com/gavicode"
MAIL = "gavicoding@gmail.com"
EMPRESA = "https://gavicode.com"
REDES = [("GitHub", GH), ("LinkedIn", LI), ("YouTube", "https://www.youtube.com/@gavicode"),
         ("Substack", "https://gavicode.substack.com"), ("Instagram", "https://www.instagram.com/gavicode/"),
         ("X", "https://x.com/gavicode"), ("Threads", "https://www.threads.com/@gavicode"),
         ("TikTok", "https://www.tiktok.com/@gavicode"), ("Facebook", "https://www.facebook.com/gavicode")]

T = {
 "pt": dict(
  titulo="Gabriel Souza: automação de TI, dados e LGPD",
  desc="Portfólio de Gabriel Souza (@GaviCode): administrador de TI e DPO. Automação em Python, TypeScript e SQL Server, infraestrutura Windows e Linux, segurança e LGPD.",
  navega="Menu", pula="Ir para o conteúdo", outra="English", outra_l="en", menu="Menu",
  nav=[("tecnologias", "Tecnologias"), ("caso", "Casos"), ("linguagens", "Código"), ("sistemas", "Sistemas"), ("projetos", "Projetos"), ("contato", "Contato")],
  cv="Currículo", comandos="Comandos", parar="Parar",
  aberto="Aberto a vagas e projetos remotos",
  frase="Administrador de TI e encarregado de dados (DPO). Automatizo trabalho repetitivo com Python, TypeScript e SQL, e protejo os dados que passam por ele.",
  b_cv="Ver currículo", b_li="Falar no LinkedIn", alt="Foto de Gabriel Souza, de óculos, barba, paletó preto e braços cruzados",
  ficha=[("Hoje", "TI e LGPD numa rede de varejo com cerca de 80 unidades e 400 computadores"),
         ("Ferramentas", "Python, TypeScript, SQL Server, Docker, Linux e Windows Server"),
         ("Formação", "Ciência da Computação, pós em Segurança da Informação e MBA em Processos")],
  ficha_c="Falar comigo",
  caso_h="Um painel levava 6,8 segundos para abrir. Agora leva 0,1.",
  caso_p="Ele perguntava ao banco de dados unidade por unidade: 85 consultas a cada abertura. Troquei por uma só, que já volta com tudo somado.",
  antes="Antes", depois="Depois", c85="85 consultas, uma por unidade", c1="1 consulta com tudo somado",
  seg="s", correr="Abrir os dois painéis", correndo="Abrindo…", de_novo="Abrir de novo",
  corrida_n="Simulação com os tempos do caso real: cada quadrado é uma unidade.",
  corrida_fim="Pronto: o painel antigo abriu em 6,8 segundos e o novo em 0,1.",
  caso_a="Ler o caso completo",
  ling_h="O código está aberto para conferir",
  ling_p="Escolha uma. O trecho saiu de um projeto meu que está aberto no GitHub.",
  onde="Onde uso", ver_arq="Ver o arquivo inteiro",
  prod_h="O que roda hoje e eu não posso mostrar",
  prod_p1="O código é fechado, então conto só o que cada trabalho resolveu. Empresa:", prod_p2=".",
  tarja="Nome da empresa, coberto de propósito. Toque para tentar tirar.",
  tarja_r=["Essa não sai.", "Nem no código da página: o nome não está aqui.", "É assim que eu trato o dado dos outros."],
  prod=[("Mapa dos serviços", "Liga unidades, setores, servidores e serviços, e a queda já aponta a causa."),
        ("Retransmissão de vendas", "Acha o lote travado e o registro que falhou, e reenvia com segurança."),
        ("Indicadores da separação", "Mostra o ritmo e a espera em cada etapa do centro de distribuição."),
        ("Agente da frota Windows", "Acompanha cerca de 400 máquinas, roda comandos remotos e se atualiza sozinho."),
        ("Vigia da replicação", "Lê as filas do SQL Server sem gravar no ERP e separa pico de travamento."),
        ("Chamados com imagem de câmera", "Busca a gravação e anexa ao chamado, tentando de novo quando a unidade está sem rede."),
        ("Copiloto de conteúdo", "Transforma áudio e print em post, e barra imagem que mostre senha, e-mail ou IP interno."),
        ("Privacidade e segurança web", "Programa de LGPD como DPO e testes do OWASP Top 10 com plano de correção."),
        ("Implantação de ERP", "Requisitos, homologação, virada em paralelo e treinamento, como Product Owner."),
        ("Entrada de notas fiscais", "Recebe os arquivos por e-mail, recoloca na fila a nota travada e baixa só o que falta."),
        ("Acesso temporário ao banco", "Cria o acesso com prazo, corta na hora certa e pede aprovação fora do expediente."),
        ("Site com mapa das unidades", "Sete páginas, com busca por cidade e serviço, e nenhuma falha de contraste na auditoria automática."),
        ("Avisos do help desk de volta", "Encerrei 109 mil chamados antigos sem disparar um único e-mail e religuei os avisos.")],
  proj_h="14 ferramentas abertas", proj_p="Quase todas nasceram de um problema que se repetia no trabalho. Abra para ver o problema, a solução e a demonstração.",
  dor="Problema", sol="Solução", res="Resultado", quem="Para quem", abrir_gh="Abrir no GitHub", video="Vídeo de demonstração, sem som",
  emp_h="Para empresas, eu atendo pela GaviCode",
  emp_p="Lá o assunto é sistema pronto, feito sob medida para tirar trabalho manual de uma equipe. Aqui é o meu trabalho como profissional.",
  emp_a="Conhecer a GaviCode",
  fim_h="Tem uma vaga ou um projeto? Me conta.",
  fim_p="Procuro trabalho remoto em automação, back-end, infraestrutura ou privacidade e segurança. Falo português e uso inglês técnico.",
  copiar="Copiar e-mail", copiado="E-mail copiado", copia_f="Não deu para copiar. O e-mail é", redes="Também estou em",
  rodape="Sem framework e sem rastreador.",
  mais=[("Privacidade", "privacidade/index.html"), ("Termos", "termos/index.html")],
  voltar="Início", imprimir="Imprimir", pdf="Baixar em PDF",
  # caso
  ct="O painel que abria em 6,8 segundos: caso de Gabriel Souza",
  cd="Como 85 consultas ao SQL Server viraram uma, e um painel de operação passou de 6,8 para 0,1 segundo.",
  ch="85 consultas viraram uma",
  cl="O painel da operação abria em 6,8 segundos. Hoje abre em 0,1.",
  cf=[("Meu papel", "Análise, código e banco de dados"), ("Usei", "SQL Server, Next.js e SVG"), ("Situação", "Em produção, com código fechado")],
  c_dor_h="O problema", c_dor=["O painel mostrava a operação de cerca de 80 unidades. Toda vez que alguém abria a tela, o sistema fazia 85 perguntas ao banco, uma por unidade, e só desenhava depois da última resposta.",
         "Ao mesmo tempo, chegavam mais de 80 e-mails de alerta por dia. Com tanto aviso, o importante se perdia."],
  c_fig_a="Antes: 85 idas e voltas", c_fig_d="Depois: uma ida e uma volta", painel="Painel", banco="Banco",
  c_fiz_h="O que eu fiz", c_fiz=[("Uma consulta só", "Juntei as 85 numa consulta que já devolve o total de cada unidade somado. O banco faz a conta uma vez."),
         ("Um mapa no lugar da lista", "Desenhei quais serviços dependem de quais. Quando um cai, dá para ver o que ele levou junto."),
         ("Um resumo por hora", "Os alertas passaram a chegar agrupados, em vez de um e-mail para cada ocorrência.")],
  c_cod_h="A troca, em código", c_cod_a="Antes, dentro de um laço", c_cod_d="Depois, uma vez só",
  c_cod_n="Exemplo refeito para esta página, com nomes inventados. O código verdadeiro é da empresa.",
  c_res_h="O resultado", c_res=[("6,8 s → 0,1 s", "para abrir o painel"), ("85 → 1", "consultas por abertura"), ("80 por dia → 1 por hora", "de e-mails avulsos para um resumo")],
  c_ab_h="Quer ver o tipo de solução funcionando?",
  c_ab="O GaviSQL reúne problemas de SQL Server que resolvi no trabalho, refeitos com dados inventados. Os scripts rodam num SQL Server 2022 de verdade a cada mudança.",
  c_ab_a="Abrir o GaviSQL no GitHub",
  # currículo
  vt="Currículo de Gabriel Souza", vd="Currículo de Gabriel Souza: administrador de TI, DPO e Product Owner. Automação, SQL Server, infraestrutura e LGPD.",
  v_cargo="Administrador de TI, DPO (LGPD) e Product Owner",
  v_res="Automatizo trabalho repetitivo de TI e protejo os dados que passam por ele. Escrevo ferramentas em Python, TypeScript, SQL e PowerShell, cuido de Windows Server e Active Directory e conduzo o programa de LGPD numa rede com cerca de 80 unidades.",
  v_dest_h="Projetos abertos", v_dest=["14 ferramentas no GitHub, 12 delas com testes automáticos. Entre elas: GaviTax (impostos novos na nota fiscal), GaviHunt (sinais de ataque em logs do Windows), GaviMask (dados pessoais em logs) e GaviSQL (casos de SQL Server)."],
  v_exp_h="Experiência", v_exp=[
   ("Ago 2021 a hoje", "Administrador de TI, DPO (LGPD) e Product Owner", "Rede de varejo com cerca de 80 unidades (nome informado na conversa)", ["Criei o agente que acompanha cerca de 400 computadores Windows e se atualiza sozinho.", "Baixei a abertura do painel de operação de 6,8 para 0,1 segundo, trocando 85 consultas por uma.", "Automatizei a entrada de notas fiscais, o reenvio de vendas e o acesso temporário ao banco de dados.", "Conduzo implantações de sistema como Product Owner e o programa de LGPD como DPO.", "Cuido de acessos no Windows Server e no Active Directory e do suporte de nível 2."]),
   ("Abr 2021 a ago 2021", "Auxiliar de TI sênior", "Mesma rede", "Início da segurança da informação e da adequação à LGPD, suporte de nível 2 para matriz e filiais, resposta a incidentes e primeiro mapeamento de riscos."),
   ("Set 2019 a abr 2021", "Auxiliar de TI", "Mesma rede", "Suporte de níveis 1 e 2, manutenção de computadores e rede, usuários e acessos no Active Directory e apoio na implantação de sistemas."),
   ("Fev 2016 a dez 2016", "Estagiário de TI", "Empresa municipal de processamento de dados", "Equipe de desenvolvimento: criação e manutenção de sistemas internos, além de suporte aos usuários.")],
  v_for_h="Formação", v_for=[("2026 a 2028", "Pós em Segurança Cibernética, UTFPR (em andamento)"), ("2023", "MBA em Gestão de Processos, Estácio"),
         ("2023", "Pós em Segurança da Informação, Estácio"), ("2019 a 2022", "Bacharelado em Ciência da Computação, Estácio")],
  v_hab_h="Conhecimentos", v_hab=[("Linguagens", "Python, TypeScript, JavaScript, T-SQL, PowerShell, C#, Bash"), ("Web", "Next.js, React, Node.js, FastAPI, HTML, CSS"),
         ("Dados", "SQL Server, PostgreSQL, MySQL, SQLite"), ("Infraestrutura", "Windows Server, Active Directory, Linux, Docker, Nginx, GitHub Actions"),
         ("Segurança", "LGPD, GDPR, OWASP Top 10, MITRE ATT&CK")],
  v_out_h="Também", v_out=["Português nativo. Inglês técnico, para leitura e documentação."],
  v_arq="Gabriel-Souza-curriculo.pdf", v_port="Portfólio", v_tel="Remoto, Brasil",
  # comandos
  cmd_t="Para onde?", cmd_p="Digite um projeto, uma linguagem ou ajuda", fechar="Fechar",
  p404_h="Esta página não existe", p404_a="Voltar ao início",
 ),
 "en": dict(
  titulo="Gabriel Souza: IT automation, data and privacy",
  desc="Portfolio of Gabriel Souza (@GaviCode): IT administrator and data protection officer. Automation in Python, TypeScript and SQL Server, Windows and Linux infrastructure, security, LGPD/GDPR.",
  navega="Menu", pula="Skip to content", outra="Português", outra_l="pt", menu="Menu",
  nav=[("tecnologias", "Tech"), ("caso", "Cases"), ("linguagens", "Code"), ("sistemas", "Systems"), ("projetos", "Projects"), ("contato", "Contact")],
  cv="Resume", comandos="Commands", parar="Stop",
  aberto="Open to remote roles and projects",
  frase="IT administrator and data protection officer (DPO). I automate repetitive work with Python, TypeScript and SQL, and protect the data that goes through it.",
  b_cv="See my resume", b_li="Message me on LinkedIn", alt="Photo of Gabriel Souza with glasses, a beard, a black suit jacket and crossed arms",
  ficha=[("Today", "IT and data protection at a retail chain with about 80 sites and 400 computers"),
         ("Tools", "Python, TypeScript, SQL Server, Docker, Linux and Windows Server"),
         ("Education", "Computer Science degree, postgrad in Information Security, MBA in Process Management")],
  ficha_c="Get in touch",
  caso_h="A dashboard took 6.8 seconds to open. Now it takes 0.1.",
  caso_p="It asked the database about one site at a time: 85 queries on every load. I replaced them with a single one that comes back already summed up.",
  antes="Before", depois="After", c85="85 queries, one per site", c1="1 query with everything summed",
  seg="s", correr="Open both dashboards", correndo="Opening…", de_novo="Open again",
  corrida_n="A simulation with the timings of the real case: each square is one site.",
  corrida_fim="Done: the old dashboard opened in 6.8 seconds and the new one in 0.1.",
  caso_a="Read the full case",
  ling_h="The code is open for you to check",
  ling_p="Pick one. The snippet comes from a project of mine that is open on GitHub.",
  onde="Where I use it", ver_arq="See the whole file",
  prod_h="Running today, but I can't show it",
  prod_p1="The code is closed, so I only tell you what each one solved. Company:", prod_p2=".",
  tarja="Company name, covered on purpose. Tap to try to remove it.",
  tarja_r=["This one stays on.", "Not in the page source either: the name isn't here.", "This is how I treat other people's data."],
  prod=[("Service map", "Links sites, sectors, servers and services, so an outage points to its cause."),
        ("Sales retransmission", "Finds the stuck batch and the record that failed, and resends it safely."),
        ("Warehouse picking numbers", "Shows throughput and waiting time at each picking stage."),
        ("Windows fleet agent", "Watches about 400 machines, runs remote commands and updates itself."),
        ("Replication watchdog", "Reads SQL Server queues without writing to the ERP and tells heavy load from a real stall."),
        ("Tickets with camera footage", "Fetches the recording and attaches it to the ticket, retrying when a site is offline."),
        ("Content copilot", "Turns voice notes and screenshots into posts, and blocks images that show a password, email or internal IP."),
        ("Privacy and web security", "Data protection program as DPO, plus OWASP Top 10 testing with a fix plan."),
        ("ERP rollouts", "Requirements, acceptance tests, parallel cutover and training, as Product Owner."),
        ("Invoice intake", "Receives files by email, requeues stuck invoices and downloads only what is missing."),
        ("Temporary database access", "Creates access with an end time, cuts it on schedule and asks for approval after hours."),
        ("Site with a location map", "Seven pages, with search by city and service, and no contrast failure in the automated audit."),
        ("Help desk alerts back on", "I closed 109 thousand old tickets without sending a single email and turned the alerts back on.")],
  proj_h="14 open-source tools", proj_p="Most of them started as a problem that kept coming back at work. Open one to see the problem, the fix and the demo.",
  dor="Problem", sol="Fix", res="Result", quem="Who it's for", abrir_gh="Open on GitHub", video="Demo video, no sound",
  emp_h="For companies, I work through GaviCode",
  emp_p="That is where I deliver ready-made systems built to take manual work off a team. This page is about my own work as a professional.",
  emp_a="Visit GaviCode",
  fim_h="Have a role or a project? Tell me about it.",
  fim_p="I'm looking for remote work in automation, back-end, infrastructure, or privacy and security. I speak Portuguese and use technical English.",
  copiar="Copy email", copiado="Email copied", copia_f="Couldn't copy it. The email is", redes="Also on",
  rodape="No framework, no trackers.",
  mais=[("Privacy (in Portuguese)", "../privacidade/index.html"), ("Terms (in Portuguese)", "../termos/index.html")],
  voltar="Home", imprimir="Print", pdf="Download PDF",
  ct="The dashboard that took 6.8 seconds: a case by Gabriel Souza",
  cd="How 85 SQL Server queries became one, and an operations dashboard went from 6.8 to 0.1 seconds.",
  ch="85 queries became one",
  cl="The operations dashboard took 6.8 seconds to open. Today it takes 0.1.",
  cf=[("My role", "Analysis, code and database"), ("I used", "SQL Server, Next.js and SVG"), ("Status", "In production, closed source")],
  c_dor_h="The problem", c_dor=["The dashboard showed the operation of about 80 sites. Every time someone opened it, the system asked the database 85 questions, one per site, and only drew the screen after the last answer.",
         "Meanwhile, more than 80 alert emails arrived every day. With that much noise, the important ones got lost."],
  c_fig_a="Before: 85 round trips", c_fig_d="After: one round trip", painel="Dashboard", banco="Database",
  c_fiz_h="What I did", c_fiz=[("A single query", "I merged the 85 into one query that returns the total of every site already summed. The database does the math once."),
         ("A map instead of a list", "I drew which services depend on which. When one goes down, you can see what it took with it."),
         ("One summary per hour", "Alerts now arrive grouped, instead of one email per event.")],
  c_cod_h="The change, in code", c_cod_a="Before, inside a loop", c_cod_d="After, just once",
  c_cod_n="Example rebuilt for this page, with made-up names. The real code belongs to the company.",
  c_res_h="The result", c_res=[("6.8 s → 0.1 s", "to open the dashboard"), ("85 → 1", "queries per load"), ("80 a day → 1 an hour", "from scattered emails to a summary")],
  c_ab_h="Want to see this kind of fix running?",
  c_ab="GaviSQL collects SQL Server problems I solved at work, rebuilt with made-up data. The scripts run on a real SQL Server 2022 on every change.",
  c_ab_a="Open GaviSQL on GitHub",
  vt="Gabriel Souza's resume", vd="Resume of Gabriel Souza: IT administrator, DPO and Product Owner. Automation, SQL Server, infrastructure and data protection.",
  v_cargo="IT Administrator, Data Protection Officer and Product Owner",
  v_res="I automate repetitive IT work and protect the data that goes through it. I write tools in Python, TypeScript, SQL and PowerShell, look after Windows Server and Active Directory, and run the data protection program at a chain with about 80 sites.",
  v_dest_h="Open source", v_dest=["14 tools on GitHub, 12 of them with automated tests. Among them: GaviTax (new Brazilian taxes on invoices), GaviHunt (signs of attack in Windows logs), GaviMask (personal data in logs) and GaviSQL (SQL Server cases)."],
  v_exp_h="Experience", v_exp=[
   ("Aug 2021 to today", "IT Administrator, DPO (LGPD) and Product Owner", "Retail chain with about 80 sites (name shared when we talk)", ["Built the agent that watches about 400 Windows computers and updates itself.", "Cut the operations dashboard from 6.8 to 0.1 seconds by replacing 85 queries with one.", "Automated invoice intake, sales retransmission and temporary database access.", "Lead system rollouts as Product Owner and the data protection program as DPO.", "Manage access on Windows Server and Active Directory, and level 2 support."]),
   ("Apr 2021 to Aug 2021", "Senior IT Assistant", "Same chain", "Started the information security and LGPD work, with level 2 support for headquarters and branches, incident response and the first risk mapping."),
   ("Sep 2019 to Apr 2021", "IT Assistant", "Same chain", "Level 1 and 2 support, computer and network maintenance, users and access in Active Directory, and help with system rollouts."),
   ("Feb 2016 to Dec 2016", "IT Intern", "Municipal data processing company", "Development team: building and maintaining internal systems, plus user support.")],
  v_for_h="Education", v_for=[("2026 to 2028", "Postgraduate in Cybersecurity, UTFPR (in progress)"), ("2023", "MBA in Process Management, Estácio"),
         ("2023", "Postgraduate in Information Security, Estácio"), ("2019 to 2022", "Bachelor's degree in Computer Science, Estácio")],
  v_hab_h="Skills", v_hab=[("Languages", "Python, TypeScript, JavaScript, T-SQL, PowerShell, C#, Bash"), ("Web", "Next.js, React, Node.js, FastAPI, HTML, CSS"),
         ("Data", "SQL Server, PostgreSQL, MySQL, SQLite"), ("Infrastructure", "Windows Server, Active Directory, Linux, Docker, Nginx, GitHub Actions"),
         ("Security", "LGPD, GDPR, OWASP Top 10, MITRE ATT&CK")],
  v_out_h="Also", v_out=["Native Portuguese. Technical English, for reading and documentation."],
  v_arq="Gabriel-Souza-resume.pdf", v_port="Portfolio", v_tel="Remote, Brazil",
  cmd_t="Where to?", cmd_p="Type a project, a language or help", fechar="Close",
  p404_h="This page doesn't exist", p404_a="Back to the start",
 ),
}

# (nome, repositórios, arquivo de onde saiu o trecho, trecho, o que o trecho faz pt/en)
LING = [
 ("Python", ["GaviTax", "GaviShield-AI", "GaviMail", "GaviSync", "GaviHunt", "GaviNota", "GaviLGPD", "GaviMask"], "GaviMask", "src/pii_guard/validators.py",
  '''def is_valid_cpf(value: str) -> bool:
    """Validate Brazilian CPF using official mod-11 check digits."""
    digits = _digits_only(value)
    if len(digits) != 11 or len(set(digits)) == 1:
        return False

    first_sum = sum(int(d) * w for d, w in zip(digits[:9], range(10, 1, -1)))
    first_digit = (first_sum * 10) % 11 % 10
    if int(digits[9]) != first_digit:
        return False
    # ...''',
  ("Confere os dígitos do CPF antes de cobrir, para não gerar alarme falso.", "Checks the digits of a Brazilian tax ID before masking it, to avoid false alarms.")),
 ("SQL", ["GaviSQL", "GaviTax"], "GaviSQL", "queries/06_contingency_backlog_two_stage.sql",
  '''SELECT
    s.store_code,
    s.store_name,
    COUNT(*)                                   AS contingency_docs,
    SUM(p.still_pending)                       AS still_pending_docs,
    MIN(CASE WHEN p.still_pending = 1 THEN p.first_contingency_at END) AS oldest_pending_at
FROM #pending AS p
JOIN dbo.stores AS s ON s.store_id = p.store_id
GROUP BY s.store_code, s.store_name
ORDER BY still_pending_docs DESC, oldest_pending_at;''',
  ("Segunda parte de uma consulta que estourava o tempo: primeiro separa o que está pendente, depois soma por loja.", "Second half of a query that used to time out: first it sets aside what is pending, then sums it per store.")),
 ("TypeScript", ["GaviWatch", "GaviCNPJ"], "GaviWatch", "src/engine/classifier.ts",
  '''const baseline = history[windowStartIdx];
const drainedDelta = Math.max(0, latest.processedTotal - baseline.processedTotal);
// ...
} else if (drainedDelta > 0 || latest.pendingCount < baseline.pendingCount) {
  status = "HIGH_LOAD";
// ...
} else {
  status = "STALLED";
// ...''',
  ("Separa uma fila cheia que está andando de uma fila que travou.", "Tells a busy queue that is moving from one that is stuck.")),
 ("PowerShell", ["GaviAccess", "GaviHunt", "GaviOps"], "GaviAccess", "AdAccessAudit/Private/Get-AuditFinding.ps1",
  '''if ($null -eq $user.LastLogonDate -and $null -ne $user.WhenCreated) {
    $age = [int][math]::Floor(($now - $user.WhenCreated).TotalDays)
    if ($age -gt $NeverLoggedOnDays) {
        $findings.Add((& $newFinding 'AAA008' $user ("Created {0:yyyy-MM-dd} ({1} days ago) and never logged on." -f $user.WhenCreated, $age) $groups $escalate))
    }
}''',
  ("Acha conta de rede criada há semanas que ninguém nunca usou.", "Finds network accounts created weeks ago that nobody ever used.")),
 ("C#", ["GaviClean"], "GaviClean", "src/OtimizaPC/Services/SystemMaintenanceService.cs",
  '''using var classeRestauracao = new ManagementClass(@"root\\default", "SystemRestore", null);
using var parametros = classeRestauracao.GetMethodParameters("CreateRestorePoint");
parametros["Description"] = descricao;
parametros["RestorePointType"] = 12; // MODIFY_SETTINGS
parametros["EventType"] = 100; // BEGIN_SYSTEM_CHANGE''',
  ("Cria, com um clique, um ponto de restauração do Windows para dar para voltar atrás.", "Creates a Windows restore point in one click, so you can go back.")),
 ("Docker", ["GaviTax", "GaviMask", "GaviSync", "GaviWatch"], "GaviTax", "Dockerfile",
  '''FROM python:3.12-slim
RUN useradd --create-home --uid 10001 auditor
WORKDIR /app
COPY pyproject.toml README.md LICENSE THIRD_PARTY_NOTICES.md ./
COPY src ./src
RUN pip install --no-cache-dir . && rm -rf /root/.cache
USER auditor
EXPOSE 8080''',
  ("Empacota a ferramenta com o mínimo e roda com um usuário comum, nunca como administrador.", "Packs the tool with the bare minimum and runs it as a regular user, never as an administrator.")),
 ("Linux", ["GaviOps"], "GaviOps", "linux/backup-postgres-docker.sh",
  '''# Lock (evita sobreposição se um dump demorar mais que o intervalo do timer)
exec 9>"${BACKUP_DIR}/.lock"
flock -n 9 || { log "já existe um backup em andamento, saindo"; exit 0; }

# Espaço livre mínimo
free_gb=$(df -P --block-size=1G "$BACKUP_DIR" | awk 'NR==2 {print $4}')
if (( free_gb < MIN_FREE_GB )); then
  log "ERRO: só ${free_gb} GB livres em ${BACKUP_DIR} (mínimo ${MIN_FREE_GB})"
  exit 1
fi''',
  ("Antes de copiar o banco, confere se já há um backup rodando e se cabe no disco.", "Before copying the database, it checks whether a backup is already running and whether it fits on the disk.")),
]

from textos_mais import MAIS  # noqa: E402

for _l in T:
    T[_l].update(MAIS[_l])
