# Fundamentos de Segurança

Base de conhecimento usada pela skill `vulnerability-analysis`.

## Conceitos

- **Vulnerabilidade:** uma fraqueza no sistema que pode ser explorada. Ex.: SQL montado concatenando a entrada do usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Ex.: um bot que varre a internet testando formulários de login.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade combinada com o estrago que isso causaria. Risco = probabilidade x impacto.
- **Exploit:** a técnica ou código que de fato abusa da vulnerabilidade.
- **Mitigação:** o que reduz a probabilidade ou o impacto (corrigir a causa, adicionar camadas, monitorar).

Sem ameaça que alcance a vulnerabilidade, o risco cai. Por isso o contexto (onde roda, quem acessa) muda a avaliação.

## Tríade CIA

| Pilar | Pergunta | Exemplo de violação |
|---|---|---|
| Confidencialidade | Só quem deve consegue ler? | Vazamento da tabela de usuários |
| Integridade | Os dados só mudam por quem deve? | Alguém altera o saldo ou a senha de outro usuário |
| Disponibilidade | O sistema está no ar quando precisa? | Tabela apagada, serviço derrubado |

## Matriz de severidade

Avalie impacto e probabilidade separadamente, depois cruze:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

**Impacto**
- Alto: dados sensíveis expostos, controle do sistema, perda de dados.
- Médio: dados pouco sensíveis, efeito limitado a um usuário ou recurso.
- Baixo: informação pública, efeito cosmético.

**Probabilidade**
- Alta: exposto na internet, sem autenticação, técnica conhecida e fácil.
- Média: exige conta válida, acesso à rede interna ou algum conhecimento.
- Baixa: exige acesso físico, privilégios altos ou condições raras.

Para casos profissionais, o padrão de mercado é o CVSS (calculadora em first.org/cvss). A matriz acima é uma simplificação didática.

## Referências que o agente cita

- **CWE** - catálogo de tipos de fraqueza. Ex.: CWE-89 (SQL Injection), CWE-79 (XSS), CWE-798 (credenciais no código), CWE-307 (sem limite de tentativas de login).
- **OWASP Top 10** - as categorias de risco mais comuns em aplicações web (Injection, Broken Access Control, Security Misconfiguration...).
- **MITRE ATT&CK** - técnicas usadas por atacantes. Exemplos úteis:
  - T1190 - Exploit Public-Facing Application
  - T1110 - Brute Force
  - T1078 - Valid Accounts
  - T1059 - Command and Scripting Interpreter

## Boas práticas

**Código**
- Use consultas parametrizadas; nunca concatene entrada do usuário em SQL ou comandos.
- Valide entrada por lista do que é permitido, não do que é proibido.
- Guarde senhas com hash lento e sal (bcrypt, argon2, scrypt), nunca em texto puro.
- Não deixe segredos no código; use variáveis de ambiente ou cofre.
- Mensagens de erro genéricas para o usuário; detalhes só no log.

**Infraestrutura**
- Menor privilégio: cada serviço e usuário só com o acesso que precisa.
- Exponha apenas as portas necessárias; feche o resto no firewall.
- SSH com chave, sem login de root e sem senha.
- Atualizações de segurança em dia.
- Logs e monitoramento para perceber tentativas de ataque.
- Backup testado antes de mexer em configuração crítica.

**Processo**
- Defesa em camadas: nenhuma proteção sozinha é suficiente.
- Revisar cada alteração antes de ir para produção (DevSecOps).
- Testar apenas sistemas próprios ou com autorização por escrito.
