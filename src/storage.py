"""Membaca dan menulis data.json. Satu-satunya modul yang menyentuh file."""
import json
from contextlib import suppress
from pathlib import Path

# Dihitung dari lokasi file ini, bukan dari folder tempat app dijalankan,
# supaya data yang sama terbaca di mana pun app dijalankan.
DATA_PATH = Path(__file__).resolve().parent.parent / "data.json"


def empty_data():
    return {"last_id": 0, "habits": [], "logs": []}


def _sibling(suffix):
    """Path di sebelah data.json, mis. data.json.bak."""
    return DATA_PATH.with_name(DATA_PATH.name + suffix)


def _is_int(value):
    # bool adalah subclass int di Python, tetapi bukan angka yang valid di sini.
    return isinstance(value, int) and not isinstance(value, bool)


def _is_valid_habit(habit):
    if not isinstance(habit, dict):
        return False
    if not _is_int(habit.get("id")) or not isinstance(habit.get("name"), str):
        return False
    habit_type = habit.get("type")
    if habit_type == "numeric":
        target = habit.get("target")
        return _is_int(target) and target >= 1
    return habit_type == "boolean"


def _is_valid_log(log):
    return (isinstance(log, dict)
            and _is_int(log.get("habit_id"))
            and isinstance(log.get("date"), str)
            and "value" in log)


def is_valid_structure(data):
    """Memeriksa apakah struktur data sesuai skema di 04_design.md."""
    if not isinstance(data, dict):
        return False
    habits = data.get("habits")
    logs = data.get("logs")
    if not _is_int(data.get("last_id")):
        return False
    if not isinstance(habits, list) or not isinstance(logs, list):
        return False
    if not all(_is_valid_habit(habit) for habit in habits):
        return False
    if not all(_is_valid_log(log) for log in logs):
        return False
    # last_id harus >= id terbesar, kalau tidak habit baru bisa
    # mendapat id yang sudah dipakai.
    return all(habit["id"] <= data["last_id"] for habit in habits)


def _backup_and_reset():
    """Mencadangkan file yang tidak bisa dipakai, lalu mulai dari data kosong."""
    try:
        DATA_PATH.replace(_sibling(".bak"))
    except OSError as error:
        warning = ("Peringatan: data.json tidak dapat dibaca dan gagal "
                   f"dicadangkan ({error})")
    else:
        warning = ("Peringatan: data.json tidak dapat dibaca, "
                   "file lama disimpan sebagai data.json.bak")
    return empty_data(), warning


def load_data():
    """Mengembalikan (data, peringatan). Peringatan None jika tidak ada masalah."""
    try:
        text = DATA_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        return empty_data(), None
    except (OSError, UnicodeDecodeError):
        return _backup_and_reset()

    if not text.strip():  # file kosong diperlakukan seperti belum ada
        return empty_data(), None

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return _backup_and_reset()

    if not is_valid_structure(data):
        return _backup_and_reset()
    return data, None


def save_data(data):
    """Mengembalikan (True, None) jika berhasil, atau (False, alasan) jika gagal.

    Ditulis ke file sementara lalu diganti, supaya data lama tidak rusak
    bila penulisan gagal di tengah jalan.
    """
    temp_path = _sibling(".tmp")
    try:
        text = json.dumps(data, indent=2, ensure_ascii=False)
        temp_path.write_text(text, encoding="utf-8")
        temp_path.replace(DATA_PATH)
        return True, None
    except OSError as error:
        with suppress(OSError):
            temp_path.unlink()
        return False, str(error)
