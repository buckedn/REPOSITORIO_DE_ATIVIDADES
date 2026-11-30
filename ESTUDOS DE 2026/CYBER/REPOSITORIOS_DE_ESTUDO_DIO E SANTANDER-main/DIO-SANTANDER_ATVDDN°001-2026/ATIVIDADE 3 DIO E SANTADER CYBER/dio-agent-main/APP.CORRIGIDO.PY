 +import hashlib
│ +import hmac
│ +import os
│ +import re
│ +import secrets
│  import sqlite3
│ -import os
│ +from pathlib import Path
│
│ -ADMIN_TOKEN = "admin_super_secreto_123"
│ +
│ +_ITERATIONS = 600_000
│ +_BACKUP_DIR = Path(__file__).resolve().parent / "backups"
│ +_BACKUP_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}\.sqlite3\Z")
│ +
│ +
│ +def _validar_usuario(usuario):
│ +    if not isinstance(usuario, str) or not usuario or len(usuario) > 64:
│ +        raise ValueError("O usuário deve ter entre 1 e 64 caracteres.")
│ +
│ +
│ +def hash_senha(senha):
│ +    """Gera um hash PBKDF2 com salt aleatório; nunca armazena a senha em texto puro."""
│ +    if not isinstance(senha, str) or len(senha) < 12:
│ +        raise ValueError("A senha deve ter pelo menos 12 caracteres.")
│ +
│ +    salt = secrets.token_bytes(16)
│ +    derivada = hashlib.pbkdf2_hmac(
│ +        "sha256", senha.encode("utf-8"), salt, _ITERATIONS
│ +    )
│ +    return f"pbkdf2_sha256${_ITERATIONS}${salt.hex()}${derivada.hex()}"
│ +
│ +
│ +def verificar_senha(senha, senha_hash):
│ +    try:
│ +        algoritmo, iteracoes, salt_hex, hash_armazenado = senha_hash.split("$")
│ +        if algoritmo != "pbkdf2_sha256":
│ +            return False
│ +        iteracoes = int(iteracoes)
│ +        if not 100_000 <= iteracoes <= 1_000_000:
│ +            return False
│ +        salt = bytes.fromhex(salt_hex)
│ +        esperado = bytes.fromhex(hash_armazenado)
│ +    except (AttributeError, TypeError, ValueError):
│ +        return False
│ +
│ +    if not isinstance(senha, str):
│ +        return False
│ +    calculado = hashlib.pbkdf2_hmac(
│ +        "sha256", senha.encode("utf-8"), salt, iteracoes
│ +    )
│ +    return hmac.compare_digest(calculado, esperado)
│ +
│
│  def iniciar_banco():
│      conn = sqlite3.connect(":memory:")
│ -    cursor = conn.cursor()
│ -
│ -    cursor.execute("""
│ +    conn.execute("""
│          CREATE TABLE usuarios (
│              id INTEGER PRIMARY KEY AUTOINCREMENT,
│ -            usuario TEXT,
│ -            senha TEXT,
│ -            saldo REAL,
│ -            cargo TEXT
│ +            usuario TEXT NOT NULL UNIQUE,
│ +            senha_hash TEXT NOT NULL,
│ +            saldo REAL NOT NULL DEFAULT 0 CHECK (saldo >= 0),
│ +            cargo TEXT NOT NULL CHECK (cargo IN ('admin', 'comum'))
│          )
│      """)
│ +    return conn
│
│
│ -    usuarios_iniciais = [
│ -        ("admin", "123456", 99999.99, "admin"),
│ -        ("joao", "senha123", 150.00, "comum"),
