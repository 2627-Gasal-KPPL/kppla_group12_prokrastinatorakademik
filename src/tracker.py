"""Mencatat habit boolean selesai dan progress habit numerik.

Tanggal (today, format YYYY-MM-DD) selalu dioper sebagai parameter agar
mudah diuji.
"""


def _find_log(data, habit_id, today):
    for log in data["logs"]:
        if log["habit_id"] == habit_id and log["date"] == today:
            return log
    return None


def _new_log(data, habit_id, today, value):
    log = {"habit_id": habit_id, "date": today, "value": value}
    data["logs"].append(log)
    return log


def is_done(data, habit_id, today):
    """Apakah habit boolean sudah ditandai hari ini."""
    return _find_log(data, habit_id, today) is not None


def mark_done(data, habit_id, today):
    """Aman dipanggil berulang: satu habit hanya punya satu log per hari."""
    if not is_done(data, habit_id, today):
        _new_log(data, habit_id, today, True)


def get_progress(data, habit_id, today):
    """Progress numerik hari ini, 0 jika belum ada log."""
    log = _find_log(data, habit_id, today)
    if log is None:
        return 0
    return log["value"]


def add_progress(data, habit_id, value, today):
    """Menambah value ke progress hari ini dan mengembalikan totalnya.

    Total boleh melebihi target.
    """
    log = _find_log(data, habit_id, today)
    if log is None:
        log = _new_log(data, habit_id, today, 0)
    log["value"] += value
    return log["value"]
