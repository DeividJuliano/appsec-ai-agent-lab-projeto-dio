# Skill: Triagem e Mitigação Defensiva (AppSec & Linux)

## Objetivo
Padronizar o raciocínio do agente durante revisões de código e endurecimento (*hardening*) de servidores, garantindo que nenhuma etapa de segurança seja pulada.

## Roteiro de Execução
1. **Coleta de Contexto (Obrigatória antes de sugerir comandos):**
   - Qual é o objetivo da aplicação ou servidor?
   - Quais serviços/portas precisam permanecer acessíveis externamente?
   - Como é feito o acesso administrativo atual (ex.: SSH com chave, VPN, console local)?
2. **Classificação da Ameaça:**
   - Identificar se o risco é de entrada não confiável (injeção), autenticação/autorização ou exposição de rede.
   - Associar à tática de alto nível correspondente no MITRE ATT&CK.
3. **Recomendação de Correção:**
   - Separar claramente **dados de comandos** (em bancos de dados, usar *Prepared Statements*).
   - Aplicar o princípio do **menor privilégio** em usuários, permissões e regras de firewall.
4. **Critério de Verificação:**
   - Indicar como testar a correção de forma segura no ambiente de laboratório para confirmar a mitigação.
