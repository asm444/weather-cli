import base64
import json
import os
import secrets
import stat
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from wheather.config import PBKDF2_SALT, PBKDF2_ITERATIONS, get_config_dir


def _get_secret_path() -> str:
    return os.path.join(get_config_dir(), ".secret")


def _get_or_create_secret() -> bytes:
    """Gera ou carrega segredo aleatório único por instalação (32 bytes).
    Este é o componente que torna a chave impossível de derivar externamente."""
    secret_path = _get_secret_path()
    if os.path.exists(secret_path):
        # Verificar que não é symlink
        if os.path.islink(secret_path):
            raise PermissionError(f"Symlink detectado em {secret_path} — possivel ataque")
        with open(secret_path, "rb") as f:
            return f.read()
    # Gerar novo segredo
    secret = secrets.token_bytes(32)
    os.makedirs(os.path.dirname(secret_path), mode=0o700, exist_ok=True)
    fd = os.open(secret_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o400)
    try:
        os.write(fd, secret)
    finally:
        os.close(fd)
    return secret


def derive_key() -> bytes:
    """Deriva chave Fernet de segredo aleatório via PBKDF2.
    O segredo é um arquivo .secret com 32 bytes aleatórios, permissão 0400."""
    material = _get_or_create_secret()
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=PBKDF2_SALT,
        iterations=PBKDF2_ITERATIONS,
    )
    raw_key = kdf.derive(material)
    return base64.urlsafe_b64encode(raw_key)


def encrypt_data(data: dict) -> bytes:
    key = derive_key()
    f = Fernet(key)
    payload = json.dumps(data).encode()
    return f.encrypt(payload)


def decrypt_data(token: bytes) -> dict:
    key = derive_key()
    f = Fernet(key)
    payload = f.decrypt(token)
    return json.loads(payload.decode())


def _is_symlink(path: str) -> bool:
    """Verifica se path é symlink (proteção contra symlink attack)."""
    try:
        return os.lstat(path).st_mode & stat.S_IFLNK == stat.S_IFLNK
    except FileNotFoundError:
        return False


def save_encrypted(path: str, data: dict) -> None:
    """Salva dict encriptado com proteção anti-symlink e escrita atômica."""
    dir_path = os.path.dirname(path)
    os.makedirs(dir_path, mode=0o700, exist_ok=True)

    # Rejeitar symlinks
    if _is_symlink(path):
        raise PermissionError(f"Symlink detectado em {path} — possivel ataque")

    encrypted = encrypt_data(data)

    # Escrita atômica: temp file + rename (evita race condition TOCTOU)
    tmp_path = path + ".tmp"
    fd = os.open(tmp_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW, 0o600)
    try:
        os.write(fd, encrypted)
    finally:
        os.close(fd)
    os.rename(tmp_path, path)


def load_encrypted(path: str) -> dict | None:
    if not os.path.exists(path):
        return None
    # Rejeitar symlinks
    if _is_symlink(path):
        return None
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
        try:
            token = os.read(fd, os.path.getsize(path))
        finally:
            os.close(fd)
        return decrypt_data(token)
    except (InvalidToken, json.JSONDecodeError, OSError):
        return None
