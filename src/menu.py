"""Tampilan terminal dan pembacaan input. Tidak mengakses file atau mengubah data."""

HEADER_WIDTH = 28
NUMBER_COLUMN_WIDTH = 4
NAME_PADDING = 2
CANCEL = object()  # tanda user memasukkan 0 untuk membatalkan aksi


def _name_column_width(names):
    return max((len(name) for name in names), default=0) + NAME_PADDING


def print_header():
    print()
    print("=" * HEADER_WIDTH)
    print("HabitCLI".center(HEADER_WIDTH, "-"))
    print("=" * HEADER_WIDTH)


def print_main_menu():
    print("1. Tambah habit")
    print("2. Hapus habit")
    print("3. Tandai habit selesai")
    print("4. Tambah progress habit")
    print("5. Lihat statistik hari ini")
    print("0. Keluar")
    print()


def print_habit_list(habits, status_fn=None):
    """Mencetak habit dengan nomor urut 1..N.

    status_fn(habit) -> str (opsional) memberi teks status atau progress
    di sebelah nama habit.
    """
    name_width = _name_column_width(habit["name"] for habit in habits)
    for number, habit in enumerate(habits, start=1):
        prefix = f"{number:<{NUMBER_COLUMN_WIDTH}}"
        if status_fn is None:
            print(f"{prefix}{habit['name']}")
        else:
            print(f"{prefix}{habit['name']:<{name_width}}{status_fn(habit)}")
    print()


def _format_stat(item):
    if item["type"] == "numeric":
        return f"{item['progress']}/{item['target']}"
    return "Selesai" if item["achieved"] else "Belum"


def print_stats(stats, achieved, total):
    """Mencetak statistik harian.

    Tiap item di stats punya kunci: name, type, achieved, dan untuk habit
    numerik juga progress dan target (lihat stats.build_daily_stats).
    """
    name_width = _name_column_width(item["name"] for item in stats)
    for item in stats:
        print(f"{item['name']:<{name_width}}{_format_stat(item)}")
    print()
    print(f"Habit tercapai: {achieved} dari {total}")


def print_message(text):
    print(text)


def print_error(text):
    # Sama dengan print_message untuk saat ini. Dipisah agar gaya pesan
    # error bisa diubah di satu tempat.
    print(text)


def ask(prompt):
    return input(prompt)


def ask_valid(prompt, validate_fn, allow_cancel=True):
    """Mengulang pertanyaan sampai input valid, lalu mengembalikan hasilnya.

    validate_fn(text) -> (True, nilai) atau (False, pesan_error).
    Input 0 diperiksa lebih dulu dan mengembalikan CANCEL tanpa validasi.
    Di main menu pakai allow_cancel=False karena 0 berarti Keluar.
    """
    while True:
        text = ask(prompt)
        if allow_cancel and text.strip() == "0":
            return CANCEL
        valid, result = validate_fn(text)
        if valid:
            return result
        print_error(result)


def wait_enter():
    ask("\nTekan Enter untuk kembali ke menu...")
