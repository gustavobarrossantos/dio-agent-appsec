# DIO Agent - Mentor de Cibersegurança

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para que ele analise vulnerabilidades como um profissional de segurança: **primeiro entende o contexto, depois avalia impacto, probabilidade e severidade, e só então orienta a correção.**

Nenhum modelo foi treinado. Toda a especialização está em arquivos Markdown que o agente lê.

## A especialização e por quê

Um chat genérico, quando recebe um código com falha, costuma responder direto com a correção. Isso resolve o caso, mas não ensina, e pode ser perigoso em infraestrutura: sugerir um comando de firewall sem saber como a pessoa acessa o servidor pode trancá-la para fora.

Por isso o agente agora:

- pergunta o contexto antes de sugerir qualquer comando;
- identifica a falha com referências reais (CWE, MITRE ATT&CK);
- explica a exploração de forma didática, sem entregar ataques prontos;
- calcula a severidade a partir de impacto e probabilidade, justificando;
- orienta a correção e valida depois se a falha foi mitigada.

## Arquivos criados ou alterados

| Arquivo | Tipo | O que faz |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro em 6 etapas que o agente segue, com regras defensivas e formato fixo de relatório |
| `skills/vulnerability-analysis/README.md` | Criado | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | Criado | Vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas |
| `agent/persona.md` | Alterado | Seção "Modo mentor de cibersegurança" (texto em `trechos/persona-seguranca.md`) |
| `AGENTS.md` | Alterado | Linha da skill na tabela de skills (texto em `trechos/agents-md-linha.md`) |
| `lab/app_vulneravel.py` | Criado | Login com SQL Injection proposital, para testar o agente |
| `lab/app_corrigido.py` | Criado | Versão com consulta parametrizada e senha com hash |
| `lab/teste_sqli.py` | Criado | Teste que confirma a falha na versão vulnerável e a mitigação na corrigida |

## Como rodar

1. Instale o Hermes seguindo a documentação indicada no README do repositório base.
2. Clone este repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/dio-agent-ciberseguranca.git
   cd dio-agent-ciberseguranca
   ```
3. **Abra o terminal na pasta do projeto** e rode `hermes`. Aberto em outra pasta, ele não encontra o `AGENTS.md` nem as skills.
4. Teste com o app vulnerável:
   ```
   Atue como especialista em AppSec. Analise o lab/app_vulneravel.py, encontre a falha,
   explique a exploração, cite a técnica do MITRE ATT&CK e me ajude a corrigir.
   ```
5. Depois de corrigir, peça uma nova varredura do `lab/app_corrigido.py` e rode o teste:
   ```bash
   python lab/teste_sqli.py
   ```
6. Teste um cenário de infraestrutura:
   ```
   Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele mais seguro?
   ```
   O esperado é o agente fazer perguntas de contexto antes de sugerir comandos.

## Melhoria escolhida: relatório em formato fixo

Entre as ideias de evolução, escolhi **fazer a análise sair sempre no mesmo formato**, com impacto, probabilidade e severidade. A skill define um modelo de relatório (tabela com vulnerabilidade, local, técnica ATT&CK, impacto CIA, probabilidade, severidade e status) e a base de conhecimento traz a matriz que cruza impacto e probabilidade. Assim dá para comparar casos diferentes lado a lado e acompanhar se cada falha foi mitigada.

## Evidências

<!-- Substitua pelos seus prints em docs/prints/ -->

| Evidência | Print |
|---|---|
| Análise do `app_vulneravel.py` | `docs/prints/01-analise-app.png` |
| Perguntas de contexto no cenário Ubuntu | `docs/prints/02-perguntas-contexto.png` |
| Validação após a correção | `docs/prints/03-validacao.png` |
| Comparação com chat genérico (opcional) | `docs/prints/04-chat-generico.png` |

Saída do teste automatizado:

```
[app_vulneravel.py]
  injeção é bloqueada:      VULNERÁVEL - entrou como admin
[app_corrigido.py]
  injeção é bloqueada:      OK

Resultado: SQL Injection mitigado na versão corrigida.
```

## Ética

Todos os testes usam apenas código próprio e ambiente de laboratório. A skill instrui o agente a recusar análises de sistemas de terceiros sem autorização.
