"""Mengelola daftar habit: tambah, hapus, dan cari."""

BOOLEAN = "boolean"
NUMERIC = "numeric"


def _normalize(name):
    return name.strip().casefold()


def name_exists(data, name):
    """Huruf besar dan kecil serta spasi di tepi dianggap sama."""
    target = _normalize(name)
    return any(_normalize(habit["name"]) == target for habit in data["habits"])


def add_habit(data, name, habit_type, target=None):
    """Membuat habit baru dan mengembalikannya.

    Id diambil dari last_id yang hanya naik, sehingga id tidak dipakai ulang
    walaupun habit dihapus (log merujuk ke id, bukan ke posisi di daftar).
    """
    data["last_id"] += 1
    habit = {"id": data["last_id"], "name": name.strip(), "type": habit_type}
    if habit_type == NUMERIC:
        habit["target"] = target
    data["habits"].append(habit)
    return habit


def get_habit(data, habit_id):
    for habit in data["habits"]:
        if habit["id"] == habit_id:
            return habit
    return None


def list_habits(data, habit_type=None):
    """Mengembalikan salinan daftar, sehingga aman diubah pemanggil."""
    if habit_type is None:
        return list(data["habits"])
    return [habit for habit in data["habits"] if habit["type"] == habit_type]


def delete_habit(data, habit_id):
    """Menghapus habit beserta semua log miliknya. habit_id harus ada."""
    habit = get_habit(data, habit_id)
    data["habits"].remove(habit)
    data["logs"] = [log for log in data["logs"] if log["habit_id"] != habit_id]
    return habit
