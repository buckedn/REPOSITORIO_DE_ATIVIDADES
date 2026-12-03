import hashlib
import hmac
import os
import re
import secrets
import sqlite3
from pathlib import Path


_ITERATIONS = 600_000
_BACKUP_DIR = Path(__file__).resolve().parent / "backups"
_BACKUP_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}\.sqlite3\Z")


def _validar_usuario(usuario):
    if not isinstance(usuario, str) or not usuario or len(usuario) > 64:
        raise ValueError("O usuário deve ter entre 1 e 64 caracteres.")


def hash_senha(senha):
    """Gera um hash PBKDF2 com salt aleatório; nunca armazena a senha em texto puro."""
    if not isinstance(senha, str) or len(senha) < 12:
        raise ValueError("A senha deve ter pelo menos 12 caracteres.")

    salt = secrets.token_bytes(16)
    derivada = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERATIONS
    )
    return f"pbkdf2_sha256${_ITERATIONS}${salt.hex()}${derivada.hex()}"


def verificar_senha(senha, senha_hash):
    try:
        algoritmo, iteracoes, salt_hex, hash_armazenado = senha_hash.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        iteracoes = int(iteracoes)
        if not 100_000 <= iteracoes <= 1_000_000:
            return False
        salt = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(hash_armazenado)
    except (AttributeError, TypeError, ValueError):
        return False

    if not isinstance(senha, str):
        return False
    calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes
    )
    return hmac.compare_digest(calculado, esperado)


def iniciar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL,
            saldo REAL NOT NULL DEFAULT 0 CHECK (saldo >= 0),
            cargo TEXT NOT NULL CHECK (cargo IN ('admin', 'comum'))
        )
    """)
    return conn


def _inserir_usuario(conn, usuario, senha, cargo, saldo=0):
    _validar_usuario(usuario)
    senha_hash = hash_senha(senha)
    conn.execute(
        "INSERT INTO usuarios (usuario, senha_hash, saldo, cargo) VALUES (?, ?, ?, ?)",
        (usuario, senha_hash, saldo, cargo),
    )
    conn.commit()
    return conn.execute(
        "SELECT id FROM usuarios WHERE usuario = ?", (usuario,)
    ).fetchone()[0]


def criar_usuario(conn, usuario, senha, saldo=0):
    """Cria uma conta comum. Contas comuns não podem escolher o próprio cargo."""
    return _inserir_usuario(conn, usuario, senha, "comum", saldo)


def criar_admin_inicial(conn, usuario, senha):
    """Cria o primeiro administrador; falha se já houver qualquer conta."""
    if conn.execute("SELECT 1 FROM usuarios LIMIT 1").fetchone() is not None:
        raise ValueError("O administrador inicial só pode ser criado no banco vazio.")
    return _inserir_usuario(conn, usuario, senha, "admin")


def login(conn, usuario, senha):
    cursor = conn.execute(
        "SELECT id, usuario, senha_hash, cargo FROM usuarios WHERE usuario = ?",
        (usuario,),
    )
    registro = cursor.fetchone()
    if registro is None or not verificar_senha(senha, registro[2]):
        return None
    return registro[0], registro[1], registro[3]


def ver_perfil(conn, id_usuario, id_solicitante):
    """Retorna apenas dados não secretos ao próprio usuário ou a um admin."""
    solicitante = conn.execute(
        "SELECT cargo FROM usuarios WHERE id = ?", (id_solicitante,)
    ).fetchone()
    if solicitante is None:
        return None
    if id_solicitante != id_usuario and solicitante[0] != "admin":
        return None

    return conn.execute(
        "SELECT usuario, saldo, cargo FROM usuarios WHERE id = ?", (id_usuario,)
    ).fetchone()


def exportar_backup(conn, nome_arquivo):
    """Cria um backup SQLite em diretório restrito, sem passar por um shell."""
    if not isinstance(nome_arquivo, str) or not _BACKUP_NAME.fullmatch(nome_arquivo):
        raise ValueError("Use um nome simples terminado em .sqlite3.")

    _BACKUP_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
    try:
        os.chmod(_BACKUP_DIR, 0o700)
    except OSError:
        pass  # As permissões podem não ser aplicáveis em alguns sistemas.

    destino = _BACKUP_DIR / nome_arquivo
    descritor = os.open(
        destino, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600
    )
    os.close(descritor)

    try:
        with sqlite3.connect(destino) as conn_backup:
            conn.backup(conn_backup)
    except Exception:
        destino.unlink(missing_ok=True)
        raise

    return destino
