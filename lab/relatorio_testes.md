# Relatório de testes — SQL Injection

Comando executado: `python lab/teste_sqli.py`
Código de saída: `0`

| Validação | Versão vulnerável (`app_vulneravel.py`) | Versão corrigida (`app_corrigido.py`) |
|---|---|---|
| Login legítimo (`maria`) | OK | OK |
| Rejeição de senha incorreta | OK | OK |
| Tentativa de bypass por SQL Injection | VULNERÁVEL — entrou como `admin` | OK — injeção bloqueada |

## Conclusão

A execução confirmou o bypass de autenticação por SQL Injection na versão vulnerável. Na versão corrigida, o login legítimo continua funcionando, a senha incorreta é recusada e a tentativa de injeção é bloqueada. O teste concluiu: “SQL Injection mitigado na versão corrigida.”
