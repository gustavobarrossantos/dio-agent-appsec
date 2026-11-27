"""
Teste automatizado de validação: confirma que o SQL Injection existe na versão
vulnerável e foi mitigado na versão corrigida.

Rodar a partir da raiz do projeto:  python lab/teste_sqli.py
"""
import app_corrigido
import app_vulneravel

ENTRADA_MALICIOSA = "' OR '1'='1"


def testar(modulo, nome):
    conn = modulo.criar_banco()
    login_normal = modulo.login(conn, "maria", "maria123")
    senha_errada = modulo.login(conn, "maria", "errada")
    injecao = modulo.login(conn, "qualquer", ENTRADA_MALICIOSA)
    print(f"[{nome}]")
    print(f"  login correto funciona:   {'OK' if login_normal else 'FALHOU'}")
    print(f"  senha errada é recusada:  {'OK' if not senha_errada else 'FALHOU'}")
    print(f"  injeção é bloqueada:      {'OK' if not injecao else 'VULNERÁVEL - entrou como ' + injecao[1]}")
    return not injecao


if __name__ == "__main__":
    testar(app_vulneravel, "app_vulneravel.py")
    mitigado = testar(app_corrigido, "app_corrigido.py")
    print("\nResultado:", "SQL Injection mitigado na versão corrigida." if mitigado else "Ainda vulnerável!")
