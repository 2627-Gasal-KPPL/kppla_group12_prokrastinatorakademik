from datetime import date
import habit_manager
import menu
import stats
import storage
import tracker
import validator
from menu import CANCEL

# Menyimpan data. Return true jika berhasil
def persist(data):
    saved, reason = storage.save_data(data)
    if not saved:
        menu.print_error(f"Gagal menyimpan data: {reason}")
    return saved

def canceled():
    menu.print_message("Aksi dibatalkan")

def handle_add_habit(data):
    menu.print_header()
    name = menu.ask_valid(
        "Nama (0 untuk batal)                       : ",
        lambda text: validator.validate_name(text, data),
    )
    if name is CANCEL:
        return canceled()

    habit_type = menu.ask_valid(
        "Tipe target (1 Boolean, 2 Numerik, 0 batal): ",
        validator.validate_type_choice,
    )
    if habit_type is CANCEL:
        return canceled()

    target = None
    if habit_type == habit_manager.NUMERIC:
        target = menu.ask_valid(
            "Target harian (0 untuk batal)             : ",
            validator.validate_positive_int,
        )
        if target is CANCEL:
            return canceled()

    habit = habit_manager.add_habit(data, name, habit_type, target)
    if persist(data):
        menu.print_message(f"Habit {habit['name']} berhasil ditambahkan")

def handle_delete_habit(data):
    menu.print_header()
    habits = habit_manager.list_habits(data)
    if not habits:
        return menu.print_message("Belum ada habit")

    menu.print_habit_list(habits)
    number = menu.ask_valid(
        "Masukkan nomor habit yang ingin dihapus (0 untuk batal): ",
        lambda text: validator.validate_list_number(text, len(habits)),
    )
    if number is CANCEL:
        return canceled()

    habit = habits[number - 1]  # nomor urut -> habit (dan idnya)
    answer = menu.ask_valid(
        f"Habit {habit['name']} akan dihapus beserta seluruh catatannya (y/n): ",
        validator.validate_yes_no,
        allow_cancel=False,
    )
    if answer == "n":
        return menu.print_message("Penghapusan dibatalkan")

    habit_manager.delete_habit(data, habit["id"])
    if persist(data):
        menu.print_message(f"Habit {habit['name']} berhasil dihapus")

def handle_mark_done(data, today):
    menu.print_header()
    habits = habit_manager.list_habits(data, habit_manager.BOOLEAN)
    if not habits:
        return menu.print_message("Belum ada habit boolean")

    print(f"Habit boolean hari ini ({today})\n")
    menu.print_habit_list(
        habits,
        lambda h: "[x] sudah" if tracker.is_done(data, h["id"], today) else "[ ] belum",
    )
    number = menu.ask_valid(
        "Masukkan nomor habit yang ditandai selesai (0 untuk batal): ",
        lambda text: validator.validate_list_number(text, len(habits)),
    )
    if number is CANCEL:
        return canceled()

    habit = habits[number - 1]
    if tracker.is_done(data, habit["id"], today):
        return menu.print_message("Habit sudah ditandai hari ini")

    tracker.mark_done(data, habit["id"], today)
    if persist(data):
        menu.print_message(f"Habit {habit['name']} ditandai selesai")

def handle_add_progress(data, today):
    menu.print_header()
    habits = habit_manager.list_habits(data, habit_manager.NUMERIC)
    if not habits:
        return menu.print_message("Belum ada habit numerik")

    print(f"Habit numerik hari ini ({today})\n")
    menu.print_habit_list(
        habits,
        lambda h: f"{tracker.get_progress(data, h['id'], today)}/{h['target']}",
    )
    number = menu.ask_valid(
        "Masukkan nomor habit (0 untuk batal): ",
        lambda text: validator.validate_list_number(text, len(habits)),
    )
    if number is CANCEL:
        return canceled()

    value = menu.ask_valid(
        "Masukkan nilai progress (0 batal)   : ",
        validator.validate_positive_int,
    )
    if value is CANCEL:
        return canceled()

    habit = habits[number - 1]
    total = tracker.add_progress(data, habit["id"], value, today)
    if persist(data):
        menu.print_message(f"Progress {habit['name']}: {total}/{habit['target']}")

def handle_daily_stats(data, today):
    menu.print_header()
    daily = stats.build_daily_stats(data, today)
    if not daily:
        return menu.print_message("Belum ada habit")

    print(f"Statistik hari ini ({today})\n")
    achieved, total = stats.count_achieved(daily)
    menu.print_stats(daily, achieved, total)

def main():
    data, warning = storage.load_data()
    try:
        if warning:
            menu.print_error(warning)

        while True:
            menu.print_header()
            menu.print_main_menu()
            choice = menu.ask_valid(
                "Pilih menu: ",
                lambda text: validator.validate_menu_choice(text, range(0, 6)),
                allow_cancel=False,  # di main menu, 0 berarti Keluar
            )
            if choice == 0:
                break

            today = date.today().isoformat()  # ditentukan ulang setiap aksi
            if choice == 1:
                handle_add_habit(data)
            elif choice == 2:
                handle_delete_habit(data)
            elif choice == 3:
                handle_mark_done(data, today)
            elif choice == 4:
                handle_add_progress(data, today)
            elif choice == 5:
                handle_daily_stats(data, today)
            menu.wait_enter()
    except (KeyboardInterrupt, EOFError):
        print()  # Ctrl+C atau input ditutup

    print("Data tersimpan. Sampai jumpa!")

if __name__ == "__main__":
    main()
