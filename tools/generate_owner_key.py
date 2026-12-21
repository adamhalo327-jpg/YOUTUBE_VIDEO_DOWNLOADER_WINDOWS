"""Create a new Ed25519 owner key pair locally; never upload the private PEM."""
from __future__ import annotations
import argparse
import base64
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

def main() -> None:
    parser = argparse.ArgumentParser(description="Create a local YVD Ed25519 owner key")
    parser.add_argument("--private-key", type=Path, required=True)
    args = parser.parse_args()
    destination = args.private_key.expanduser().resolve()
    if destination.exists():
        raise SystemExit("Odmowa: plik już istnieje. Wybierz nową ścieżkę; niczego nie nadpisano.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    key = Ed25519PrivateKey.generate()
    pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    with destination.open("xb") as handle:
        handle.write(pem)
    try:
        destination.chmod(0o600)
    except OSError:
        pass
    public = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    print("Nowy klucz prywatny zapisano lokalnie:", destination)
    print("PUBLIC KEY (Base64) — można bezpiecznie przekazać do rejestracji:")
    print(base64.b64encode(public).decode("ascii"))
    print("UWAGA: nowy klucz nie jest jeszcze zaufany przez aplikację ani generator.")

if __name__ == "__main__":
    main()
