"""
Versão corrigida do app de laboratório.
Correção principal: consulta parametrizada (o banco trata a entrada como dado, nunca como SQL).
Camada extra: senhas guardadas com hash + sal (PBKDF2), nunca em texto puro.

Rodar:  python lab/app_corrigido.py
"""
import hashlib
import hmac
import os
import sqlite3


def gerar_hash(senha, sal=None):
    sal = sal or os.urandom(16)
    h = hashlib.pbkdf2_hmac("sha256", senha.encode(), sal, 200_000)
    return sal.hex() + ":" + h.hex()


def conferir_senha(senha, armazenado):
    sal_hex, _ = armazenado.split(":")
    return hmac.compare_digest(gerar_hash(senha, bytes.fromhex(sal_hex)), armazenado)


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, senha_hash TEXT)")
    for u, s in [("admin", "S3nh@Forte"), ("maria", "maria123")]:
        conn.execute("INSERT INTO usuarios (usuario, senha_hash) VALUES (?, ?)", (u, gerar_hash(s)))
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # CORRIGIDO: placeholder "?" - o valor digitado nunca vira parte do SQL
    linha = conn.execute(
        "SELECT id, usuario, senha_hash FROM usuarios WHERE usuario = ?", (usuario,)
    ).fetchone()
    if linha and conferir_senha(senha, linha[2]):
        return linha[0], linha[1]
    return None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Bem-vindo, {resultado[1]}!")
    else:
        print("Usuário ou senha inválidos.")
