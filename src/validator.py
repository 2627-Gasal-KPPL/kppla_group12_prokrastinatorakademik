# Validasi input dari user

import re
import habit_manager

INT_PATTERN = re.compile(r"-?[0-9]+", re.ASCII)

# Mengubah teks menjadi int
def parse_int(text):
    text = text.strip()
    if INT_PATTERN.fullmatch(text):
        return int(text)
    return None

def validate_menu_choice(text, valid_options):
    number = parse_int(text)
    if number is None or number not in valid_options:
        return False, "Pilihan tidak valid"
    return True, number

def validate_name(text, data):
    name = text.strip()
    if not name:
        return False, "Nama habit tidak boleh kosong"
    if habit_manager.name_exists(data, name):
        return False, "Habit sudah ada"
    return True, name

def validate_type_choice(text):
    choice = text.strip()
    if choice == "1":
        return True, habit_manager.BOOLEAN
    if choice == "2":
        return True, habit_manager.NUMERIC
    return False, "Pilihan tidak valid"

def validate_positive_int(text):
    number = parse_int(text)
    if number is None or number < 1:
        return False, "Masukkan angka lebih dari 0"
    return True, number

def validate_list_number(text, count):
    number = parse_int(text)
    if number is None:
        return False, "Masukkan angka"
    if number < 1 or number > count:
        return False, "Habit tidak ditemukan"
    return True, number

def validate_yes_no(text):
    answer = text.strip().lower()
    if answer in ("y", "n"):
        return True, answer
    return False, "Masukkan y atau n"
