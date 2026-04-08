import json
import os
import tempfile
from unittest.mock import patch
from wheather.crypto import derive_key, encrypt_data, decrypt_data, save_encrypted, load_encrypted, _get_or_create_secret


def test_secret_is_created_on_first_call(tmp_path):
    secret_path = tmp_path / ".secret"
    with patch("wheather.crypto._get_secret_path", return_value=str(secret_path)):
        secret = _get_or_create_secret()
    assert len(secret) == 32
    assert secret_path.exists()
    # Permissão 0400 (read-only owner)
    mode = oct(os.stat(secret_path).st_mode)[-3:]
    assert mode == "400"


def test_secret_is_stable(tmp_path):
    secret_path = tmp_path / ".secret"
    with patch("wheather.crypto._get_secret_path", return_value=str(secret_path)):
        s1 = _get_or_create_secret()
        s2 = _get_or_create_secret()
    assert s1 == s2


def test_different_secrets_produce_different_keys(tmp_path):
    path1 = tmp_path / "s1"
    path2 = tmp_path / "s2"
    with patch("wheather.crypto._get_secret_path", return_value=str(path1)):
        key1 = derive_key()
    with patch("wheather.crypto._get_secret_path", return_value=str(path2)):
        key2 = derive_key()
    assert key1 != key2


def test_encrypt_decrypt_roundtrip():
    data = {"lat": -23.55, "lon": -46.63}
    encrypted = encrypt_data(data)
    decrypted = decrypt_data(encrypted)
    assert decrypted == data


def test_decrypt_wrong_key_fails():
    data = {"lat": -23.55, "lon": -46.63}
    encrypted = encrypt_data(data)
    with patch("wheather.crypto.derive_key", return_value=b"A" * 44):
        try:
            decrypt_data(encrypted)
            assert False, "Deveria ter falhado"
        except Exception:
            pass


def test_save_and_load_encrypted_file():
    data = {"cidade": "Sao Paulo", "temp": 22}
    with tempfile.NamedTemporaryFile(suffix=".enc", delete=False) as f:
        path = f.name
    try:
        save_encrypted(path, data)
        mode = oct(os.stat(path).st_mode)[-3:]
        assert mode == "600"
        loaded = load_encrypted(path)
        assert loaded == data
    finally:
        os.unlink(path)


def test_load_encrypted_missing_file_returns_none():
    result = load_encrypted("/tmp/nao_existe_wheather_test.enc")
    assert result is None


def test_save_rejects_symlink(tmp_path):
    target = tmp_path / "real.enc"
    target.write_bytes(b"old")
    link = tmp_path / "link.enc"
    link.symlink_to(target)
    try:
        save_encrypted(str(link), {"a": 1})
        assert False, "Deveria rejeitar symlink"
    except PermissionError:
        pass


def test_load_rejects_symlink(tmp_path):
    target = tmp_path / "real.enc"
    target.write_bytes(b"data")
    link = tmp_path / "link.enc"
    link.symlink_to(target)
    result = load_encrypted(str(link))
    assert result is None


def test_secret_rejects_symlink(tmp_path):
    target = tmp_path / "real_secret"
    target.write_bytes(b"x" * 32)
    link = tmp_path / ".secret"
    link.symlink_to(target)
    with patch("wheather.crypto._get_secret_path", return_value=str(link)):
        try:
            _get_or_create_secret()
            assert False, "Deveria rejeitar symlink"
        except PermissionError:
            pass
