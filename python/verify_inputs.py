"""Проверка содержимого CSV до подключения к базе."""
import hashlib

SUBMISSION = {
    "d28df8e5d78a7aedcfb03693c5d42f0f0a38557470b5c8201cafce326e5c567d": "FOIA_7a_FY1991_FY1999_asof_260930.csv",
    "e0122bce7e468fc1c4bb6f0a24100bfa0ead8c6065332a2b28cb01671ba5273e": "FOIA_7a_FY2000_FY2009_asof_260930.csv",
    "39aa32b71fb5dbb4bfb178c9b3d597c92bb6903622027c2f8360d13e57d0abb2": "FOIA_7a_FY2010_FY2019_asof_260930.csv",
    "b56194df6da2c22c318fcfc9f8f087152bc54e2be391c4cc70316514c37ef8e6": "FOIA_7a_FY2020_Present_asof_260930.csv",
}


def verify_inputs(paths, submission=False):
    seen = {}
    for path in paths:
        digest = hashlib.sha256()
        with path.open("rb") as source:
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(chunk)
        key = digest.hexdigest()
        if key in seen:
            raise ValueError(f"Одинаковое содержимое CSV: {seen[key]} и {path}")
        if submission and key not in SUBMISSION:
            raise ValueError(f"{path}: SHA-256 {key} отсутствует в контрольной выгрузке")
        seen[key] = path
    if submission:
        missing = [name for key, name in SUBMISSION.items() if key not in seen]
        if missing:
            raise ValueError("Отсутствуют файлы контрольной выгрузки: " + ", ".join(missing))
