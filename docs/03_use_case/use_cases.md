# Use Cases: HabitCLI

![Use case diagram](use_case_diagram.jpg)

## Ketentuan Umum

Berlaku untuk semua use case di bawah ini.

- **Hari ini:** tanggal pada jam sistem lokal, ditentukan ulang setiap kali user menjalankan aksi (bukan hanya saat app dibuka).
- **Nomor habit:** nomor urut pada daftar yang sedang ditampilkan (misalnya pada UC3 hanya habit boolean), bukan id habit.
- **Batal:** pada setiap prompt isian, user dapat memasukkan `0` untuk membatalkan aksi. App menampilkan "Aksi dibatalkan" lalu kembali ke main menu, dan `data.json` tidak berubah. `0` diperiksa lebih dulu sebelum aturan validasi lain, sehingga tidak dianggap input salah. Di main menu, `0` berarti Keluar. Pada konfirmasi hapus (y/n), user membatalkan dengan menjawab `n`.
- **Gagal menyimpan:** jika penulisan `data.json` gagal, app menampilkan "Gagal menyimpan data: <alasan>", tetap berjalan, dan kembali ke main menu.

## UC1: Tambah Habit
- **Actor:** User
- **Requirement:** FR-01, NFR-01, NFR-03, NFR-04, NFR-05
- **Main steps:**
  1. User memilih menu "Tambah habit"
  2. User mengisi nama habit
  3. User memilih tipe habit (1. Boolean, 2. Numerik)
  4. Jika tipe numerik, user mengisi target harian
  5. App menyimpan habit ke `data.json`
  6. App menampilkan "Habit <nama> berhasil ditambahkan"
- **Wrong input:**
  - Nama kosong (termasuk hanya spasi): app menampilkan "Nama habit tidak boleh kosong"
  - Nama sudah ada (huruf besar dan kecil dianggap sama): app menampilkan "Habit sudah ada"
  - Tipe bukan 1 atau 2: app menampilkan "Pilihan tidak valid"
  - Target bukan angka atau negatif: app menampilkan "Masukkan angka lebih dari 0"
- **Alternative flow:**
  - User memasukkan `0` pada nama, tipe, atau target: app menampilkan "Aksi dibatalkan", habit tidak dibuat
  - Konsekuensinya, habit dengan nama persis "0" tidak dapat dibuat

## UC2: Hapus Habit
- **Actor:** User
- **Requirement:** FR-02, NFR-01, NFR-03, NFR-04, NFR-05
- **Main steps:**
  1. User memilih menu "Hapus habit"
  2. App menampilkan daftar habit bernomor
  3. User memilih nomor habit pada daftar
  4. App meminta konfirmasi bahwa habit akan dihapus beserta seluruh catatannya (y/n)
  5. User menjawab "y"
  6. App menghapus habit beserta seluruh catatannya dari `data.json`
  7. App menampilkan "Habit <nama> berhasil dihapus"
- **Wrong input:**
  - Belum ada habit: app menampilkan "Belum ada habit" dan kembali ke main menu
  - Nomor negatif atau lebih besar dari jumlah habit pada daftar: app menampilkan "Habit tidak ditemukan"
  - Bukan angka: app menampilkan "Masukkan angka"
  - Konfirmasi selain y atau n: app menampilkan "Masukkan y atau n"
- **Alternative flow:**
  - User memasukkan `0` pada nomor habit: app menampilkan "Aksi dibatalkan"
  - Konfirmasi "n": app menampilkan "Penghapusan dibatalkan" dan kembali ke main menu

## UC3: Tandai Habit Selesai
- **Actor:** User
- **Requirement:** FR-03, NFR-01, NFR-03, NFR-04, NFR-05
- **Main steps:**
  1. User memilih menu "Tandai habit selesai"
  2. App menampilkan daftar habit boolean beserta status hari ini
  3. User memilih nomor habit pada daftar (hanya habit boolean)
  4. App mencatat habit selesai untuk hari ini di `data.json`
  5. App menampilkan "Habit <nama> ditandai selesai"
- **Wrong input:**
  - Tidak ada habit boolean: app menampilkan "Belum ada habit boolean" dan kembali ke main menu
  - Nomor negatif atau lebih besar dari jumlah habit pada daftar: app menampilkan "Habit tidak ditemukan"
  - Bukan angka: app menampilkan "Masukkan angka"
  - Sudah ditandai hari ini: app menampilkan "Habit sudah ditandai hari ini" dan kembali ke main menu
- **Alternative flow:**
  - User memasukkan `0` pada nomor habit: app menampilkan "Aksi dibatalkan"

## UC4: Tambah Progress Habit Numerik
- **Actor:** User
- **Requirement:** FR-04, NFR-01, NFR-03, NFR-04, NFR-05
- **Main steps:**
  1. User memilih menu "Tambah progress habit"
  2. App menampilkan daftar habit numerik beserta progress hari ini
  3. User memilih nomor habit pada daftar (hanya habit numerik)
  4. User mengisi nilai progress
  5. App menambahkan nilai ke progress hari ini di `data.json`
  6. App menampilkan "Progress <nama>: <total>/<target>"
- **Wrong input:**
  - Tidak ada habit numerik: app menampilkan "Belum ada habit numerik" dan kembali ke main menu
  - Nomor negatif atau lebih besar dari jumlah habit pada daftar: app menampilkan "Habit tidak ditemukan"
  - Nomor bukan angka: app menampilkan "Masukkan angka"
  - Nilai progress bukan angka atau negatif: app menampilkan "Masukkan angka lebih dari 0"
- **Alternative flow:**
  - User memasukkan `0` pada nomor habit atau nilai progress: app menampilkan "Aksi dibatalkan"
  - Total progress melebihi target (misalnya `10/8`): bukan error, nilai tetap disimpan dan ditampilkan apa adanya

## UC5: Lihat Statistik Hari Ini
- **Actor:** User
- **Requirement:** FR-05, NFR-01, NFR-02, NFR-03
- **Precondition:**
  1. App sudah berjalan dan menampilkan main menu
  2. Data sudah dimuat dari `data.json` saat app dimulai:
     - `data.json` belum ada atau kosong: app memakai data kosong
     - `data.json` rusak: app menyimpan file lama sebagai `data.json.bak`, menampilkan peringatan, lalu memakai data kosong
- **Postcondition:** Data di `data.json` tidak berubah (UC5 hanya menampilkan)
- **Main steps:**
  1. User memilih menu "Lihat statistik hari ini"
  2. App menentukan tanggal hari ini dan mengambil catatan hari ini dari data yang sudah dimuat
  3. App menampilkan status tiap habit (boolean: Selesai atau Belum, numerik: progress/target)
  4. App menampilkan ringkasan "Habit tercapai: <jumlah tercapai> dari <jumlah habit>"
- **Wrong input:**
  - Belum ada habit: app menampilkan "Belum ada habit" dan kembali ke main menu
- **Catatan:** sebuah habit dihitung **tercapai** jika habit boolean sudah selesai hari ini, atau progress habit numerik >= target

## UC6: Validasi Input
- **Actor:** App (internal, dipanggil oleh UC1, UC2, UC3, UC4, dan saat memilih menu utama)
- **Requirement:** NFR-04, NFR-05
- **Main steps:**
  1. App menerima input dari user
  2. App memeriksa apakah input adalah `0` (batal). Jika ya, validasi dihentikan dan aksi dibatalkan (kecuali di main menu, `0` berarti Keluar)
  3. App memeriksa input sesuai aturan:
     - Nama habit: spasi di awal dan akhir dibuang, tidak kosong, tidak sama dengan habit lain (huruf besar dan kecil dianggap sama)
     - Tipe habit: hanya 1 atau 2
     - Angka (target atau progress): bilangan bulat > 0
     - Nomor habit: bilangan bulat antara 1 dan jumlah habit pada daftar yang ditampilkan
     - Konfirmasi: hanya y atau n
     - Pilihan menu utama: angka yang ada di daftar menu
  4. Jika valid, app melanjutkan proses ke use case yang memanggil
- **Wrong input:**
  - Input tidak sesuai aturan: app menampilkan pesan error yang sesuai (lihat pesan pada UC1 sampai UC4, serta "Pilihan tidak valid" untuk menu utama) dan meminta user mengisi ulang