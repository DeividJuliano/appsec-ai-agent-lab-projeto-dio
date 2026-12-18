# 🛡️ AppSec AI Agent Lab: Mitigação de SQLi e Engenharia de Personas Defensivas

Este repositório documenta um laboratório prático de **Application Security (AppSec)** e **AI Security**, demonstrando como configurar, treinar e validar um agente de IA para atuar como especialista em segurança defensiva.

## 🎯 Objetivos do Projeto
1. **Análise de Código Vulnerável:** Submeter um código Python/SQLite com falha de concatenação de SQL para revisão de um agente especialista.
2. **Correção e Validação:** Aplicar consultas parametrizadas (*Prepared Statements*) e revalidar a mitigação.
3. **Engenharia de Prompt Defensiva (`AGENTS.md` & `Skills`):** Criar diretrizes que forçam o agente a seguir uma metodologia defensiva, coletando contexto antes de sugerir comandos ou alterações.
4. **Teste de Comportamento:** Validar o agente diante de um cenário real (servidor Ubuntu exposto na internet).

## 📂 Estrutura do Projeto
* `app/app_vulnerable.py`: Endpoint de login propositalmente vulnerável a SQL Injection.
* `app/app_secure.py`: Versão corrigida utilizando *parameterized queries*.
* `AGENTS.md`: Definição de persona, regras de engajamento e restrições do agente.
* `skills/appsec_defense.md`: Roteiro lógico de triagem e mitigação sem respostas engessadas.
* `docs/validation_log.md`: Evidências das interações e validações com o agente.

## 🛠️ Tecnologias Utilizadas
* **Python 3** & **Flask** (Estrutura da aplicação)
* **SQLite3** (Banco de dados local para laboratório)
* **MITRE ATT&CK** (Mapeamento tático de ameaças)
