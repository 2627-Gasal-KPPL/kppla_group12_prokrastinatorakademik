# Use Cases: HabitCLI

![Use case diagram](use_case_diagram.jpg)

## UC1: Tambah Habit
- **Actor:** User
- **Requirement:** FR-01, NFR-01, NFR-03
- **Main steps:**
  1. User memilih menu "Tambah habit"
  2. User mengisi nama habit
  3. User memilih tipe habit (1. Boolean, 2. Numerik)
  4. Jika tipe numerik, user mengisi target harian
  5. App menyimpan habit ke `data.json`
  6. App menampilkan "Habit <nama> berhasil ditambahkan"
- **Wrong input:**
  - Nama kosong: app menampilkan "Nama habit tidak boleh kosong"
  - Nama sudah ada: app menampilkan "Habit sudah ada"
  - Tipe bukan 1 atau 2: app menampilkan "Pilihan tidak valid"
  - Target bukan angka atau kurang dari 1: app menampilkan "Masukkan angka lebih dari 0"

## UC2: Hapus Habit
- **Actor:** User
- **Requirement:** FR-02, NFR-01, NFR-03
- **Main steps:**
  1. User memilih menu "Hapus habit"
  2. App menampilkan daftar habit bernomor
  3. User memilih nomor habit
  4. App meminta konfirmasi (y/n)
  5. User menjawab "y"
  6. App menghapus habit dari `data.json`
  7. App menampilkan "Habit <nama> berhasil dihapus"
- **Wrong input:**
  - Belum ada habit: app menampilkan "Belum ada habit"
  - Nomor tidak ditemukan: app menampilkan "Habit tidak ditemukan"
  - Bukan angka: app menampilkan "Masukkan angka"
  - Konfirmasi "n": penghapusan dibatalkan

## UC3: Tandai Habit Selesai
- **Actor:** User
- **Requirement:** FR-03, NFR-01, NFR-03
- **Main steps:**
  1. User memilih menu "Tandai habit selesai"
  2. App menampilkan daftar habit boolean beserta status hari ini
  3. User memilih nomor habit
  4. App mencatat habit selesai untuk hari ini di `data.json`
  5. App menampilkan "Habit <nama> ditandai selesai"
- **Wrong input:**
  - Tidak ada habit boolean: app menampilkan "Belum ada habit boolean"
  - Nomor tidak ditemukan: app menampilkan "Habit tidak ditemukan"
  - Bukan angka: app menampilkan "Masukkan angka"
  - Sudah ditandai hari ini: app menampilkan "Habit sudah ditandai hari ini"

## UC4: Tambah Progress Habit Numerik
- **Actor:** User
- **Requirement:** FR-04, NFR-01, NFR-03
- **Main steps:**
  1. User memilih menu "Tambah progress"
  2. App menampilkan daftar habit numerik beserta progress hari ini
  3. User memilih nomor habit
  4. User mengisi nilai progress
  5. App menambahkan nilai ke progress hari ini di `data.json`
  6. App menampilkan "Progress <nama>: <total>/<target>"
- **Wrong input:**
  - Tidak ada habit numerik: app menampilkan "Belum ada habit numerik"
  - Nomor tidak ditemukan: app menampilkan "Habit tidak ditemukan"
  - Nilai bukan angka, negatif, atau nol: app menampilkan "Masukkan angka lebih dari 0"

## UC5: Lihat Statistik Harian
- **Actor:** User
- **Requirement:** FR-05, NFR-01, NFR-02
- **Precondition:**
  1. App sudah berjalan dan menampilkan main menu
  2. Data sudah dimuat dari `data.json` saat app dimulai:
     - `data.json` belum ada atau kosong: app memakai data kosong
     - `data.json` rusak: app menyimpan file lama sebagai `data.json.bak`, menampilkan peringatan, lalu memakai data kosong
- **Postcondition:** Data di `data.json` tidak berubah (UC5 hanya menampilkan)
- **Main steps:**
  1. User memilih menu "Statistik harian"
  2. App membaca data hari ini dari `data.json`
  3. App menampilkan status tiap habit (boolean: selesai atau belum, numerik: progress/target)
  4. App menampilkan ringkasan jumlah habit yang tercapai
- **Wrong input:**
  - Belum ada habit: app menampilkan "Belum ada habit"
  - `data.json` rusak: app memakai data kosong dan tidak crash

## UC6: Validasi Input
- **Actor:** App (internal, dipanggil oleh UC1 dan UC4)
- **Requirement:** NFR-03
- **Main steps:**
  1. App menerima input dari user
  2. App memeriksa input sesuai aturan:
     - Nama habit tidak kosong dan tidak duplikat
     - Tipe habit hanya 1 atau 2
     - Angka (target atau progress) harus numerik dan lebih dari 0
     - Pilihan menu atau nomor habit harus ada dalam daftar
  3. Jika valid, app melanjutkan proses ke use case yang memanggil
- **Wrong input:**
  - Input tidak sesuai aturan: app menampilkan pesan error dan meminta user mengisi ulang