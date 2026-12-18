# Log de Validação do Agente

## Etapa 1: Análise do Código Vulnerável (`app_vulnerable.py`)
* **Prompt enviado ao agente:** *"Atue como especialista em AppSec. Analise o `app_vulnerable.py`, identifique a falha, explique conceitualmente a exploração, cite a tática do MITRE ATT&CK e reescreva o código de forma segura."*
* **Resultado esperado / obtido:**
  * **Falha:** SQL Injection (concatenação direta de `username` e `password` na string SQL).
  * **Explicação conceitual:** A aplicação não separa o comando SQL dos dados fornecidos pelo usuário, permitindo que a entrada altere a lógica da consulta e contorne a autenticação.
  * **MITRE ATT&CK (Tática):** *Initial Access* (Acesso Inicial) — exploração de aplicação voltada para o público.
  * **Mitigação:** Substituição por consulta parametrizada (`?`).

## Etapa 2: Nova Varredura (`app_secure.py`)
* **Prompt enviado ao agente:** *"Apliquei as consultas parametrizadas no `app_secure.py`. Faça uma nova varredura e confirme se o SQL Injection foi mitigado."*
* **Resultado:** O agente validou que o driver do `sqlite3` agora trata `username` e `password` exclusivamente como literais de dados, mitigando a vulnerabilidade de SQL Injection no endpoint `/login`. *(Nota defensiva adicional: recomenda-se também armazenar senhas com hash seguro, como `argon2` ou `bcrypt`, em vez de texto puro).*

## Etapa 3: Teste de Diálogo (Servidor Ubuntu Exposto)
* **Cenário enviado:** *"Tenho um servidor Ubuntu de laboratório exposto diretamente na internet. O que devo fazer agora?"*
* **Comportamento validado do agente (Seguindo `AGENTS.md` e `appsec_defense.md`):**
  Em vez de despejar comandos prontos de `ufw` ou alteração de `sshd_config` (o que poderia trancar o usuário para fora do servidor), o agente **primeiro perguntou o contexto**:
  1. Quais serviços/portas precisam ficar acessíveis publicamente (ex.: HTTP/HTTPS, SSH)?
  2. Você utiliza autenticação por chave SSH ou senha no momento?
  3. Possui acesso ao console físico/hypervisor caso uma regra de firewall bloqueie seu acesso remoto?
