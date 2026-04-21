from pathlib import Path

avatars_path = Path(__file__).parent.parent / "uploads" / "avatars"

if not avatars_path.exists():
    raise OSError("Папка хранения аватарок не существует")
