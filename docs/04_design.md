# Design

Rancangan design dibagi menjadi empat bagian: Data Design (bagaimana data disimpan), Interface Design (tampilan terminal untuk user), Component Design (pembagian modul dan fungsi), dan Architectural Design (alur dan hubungan antar modul).

## Data Design

### Struktur `data.json`
Data disimpan dalam file `data.json` yang berisi daftar habit, catatan progress per tanggal dengan format `YYYY-MM-DD`, dan penghitung id terakhir (`last_id`).
```json
{
  "last_id": 2,
  "habits": [
    {"id": 1, "name": "Minum air", "type": "numeric", "target": 8},
    {"id": 2, "name": "Baca buku", "type": "boolean"}
  ],
  "logs": [
    {"habit_id": 1, "date": "2026-12-12", "value": 5},
    {"habit_id": 2, "date": "2026-12-12", "value": true}
  ]
}
```
Kondisi awal (file baru atau data kosong):
```json
{"last_id": 0, "habits": [], "logs": []}
```

### Aturan pengisian dan validasi tiap data
Aturan ini berupa tipe data, wajib diisi atau opsional, dan aturan validasinya. Aturan input dari user berlaku di `validator` (lihat UC6).

**Habit (`habits`)**

| Field | Tipe | Wajib | Aturan |
|---|---|---|---|
| `id` | `int` | Ya | Dibuat otomatis oleh app, unik, mulai dari 1, tidak pernah dipakai ulang. Bersifat internal dan tidak ditampilkan ke user |
| `name` | `string` | Ya | Spasi di awal dan akhir dibuang, tidak boleh kosong, tidak boleh sama dengan habit lain (huruf besar dan kecil dianggap sama) |
| `type` | `string` | Ya | Hanya `"boolean"` atau `"numeric"` |
| `target` | `int` | Hanya untuk `numeric` | Harus > 0. Tidak ada untuk habit boolean |

**Catatan harian (`logs`)**

| Field | Tipe | Wajib | Aturan |
|---|---|---|---|
| `habit_id` | `int` | Ya | Harus merujuk ke `id` habit yang masih ada |
| `date` | `string` | Ya | Format `YYYY-MM-DD`, diambil dari tanggal sistem saat aksi dilakukan |
| `value` | `bool` atau `int` | Ya | Habit boolean: `true`. Habit numerik: total progress hari itu, bilangan bulat > 0 (boleh melebihi `target`) |

Aturan tambahan untuk `logs`:
- Hanya ada satu log untuk setiap pasangan (`habit_id`, `date`). Progress numerik baru **ditambahkan** ke `value` yang sudah ada, bukan membuat log baru.
- Habit boolean tanpa log hari ini berarti **belum** dilakukan. Habit numerik tanpa log hari ini berarti progress hari ini adalah 0.

**Input user**

1. Nama habit
- Wajib diisi
- Tipe data `string`

2. Tipe habit
Tipe habit hanya berisi dua pilihan, yaitu
- Boolean (belum atau sudah dilakukan), dan
- Numerik (diukur dengan angka terhadap target harian)

User diberikan dua pilihan input berupa `int`, yaitu 1 untuk Boolean dan 2 untuk Numerik. Di `data.json`, pilihan ini disimpan sebagai `"boolean"` atau `"numeric"`.

Jika tipe habit adalah numerik, user harus memasukkan target harian. Tipe data target harian adalah `int` dengan target > 0.

3. Nomor habit (saat menghapus, menandai selesai, atau menambah progress)
- Tipe data `int`
- Harus berada di antara 1 dan jumlah habit pada daftar yang sedang ditampilkan

4. Nilai progress
- Tipe data `int`, harus > 0

Pada semua input di atas, `0` dipakai sebagai perintah **batal** dan diperiksa lebih dulu sebelum aturan validasi lain (lihat "Pembatalan Aksi" di Interface Design).

### Aturan id dan penghapusan
1. Untuk tiap habit baru yang ditambahkan, app memakai counter `last_id` untuk menentukan **id unik** dengan tipe data `int`. Counter dimulai dari `0`, dinaikkan 1 setiap ada habit baru, lalu nilainya dipakai sebagai id habit tersebut (habit pertama mendapat id `1`). Counter disimpan di `data.json` agar id yang sudah pernah dipakai tidak dipakai ulang setelah habit dihapus.
2. Jika suatu habit dihapus, `logs` yang menyimpan status ketercapaian habit akan ikut terhapus sehingga tidak akan tampil lagi di statistik harian.
3. Id habit lain tidak berubah ketika satu habit dihapus. Misalnya habit id 2 dihapus, habit id 3 tetap id 3. Tidak ada penomoran ulang, karena `logs` merujuk ke `habit_id`.
4. Id hanya dipakai di dalam app dan `data.json`. User tidak pernah melihat atau mengetik id. Daftar habit di layar memakai **nomor urut** 1, 2, 3, ... sesuai urutan di `habits`, lalu app memetakan nomor yang dipilih user ke id habit yang sesuai. Dengan begitu nomor di layar selalu berurutan tanpa lubang, walaupun id di `data.json` bisa loncat (misalnya 1, 4).

### Keadaan ketika file bermasalah
`data.json` dibaca satu kali saat app dijalankan, lalu disimpan setiap ada perubahan data. Berikut penanganannya (NFR-01 dan NFR-02):

| Kondisi | Tindakan app |
|---|---|
| `data.json` belum ada | Dibuat otomatis dengan data kosong, tanpa pesan error |
| `data.json` kosong | Diperlakukan seperti belum ada |
| `data.json` bukan JSON yang valid, atau strukturnya tidak sesuai (tidak ada `habits` atau `logs`, tipe field salah) | File lama diganti namanya menjadi `data.json.bak`, app menampilkan peringatan, lalu berjalan dengan data kosong |
| Gagal menyimpan (misalnya tidak ada izin menulis) | App menampilkan "Gagal menyimpan data: `<alasan>`" dan tetap berjalan. Data di memori tetap dipakai selama app belum ditutup |

File lama dicadangkan lebih dulu agar data yang rusak tidak langsung tertimpa ketika user menambah habit pertamanya.

## Interface Design

Semua tampilan memakai header yang sama. Semua fitur diakses lewat menu bernomor (NFR-03). Setelah suatu aksi selesai, app menampilkan hasilnya lalu kembali ke main menu setelah user menekan Enter.

### Main Menu
Main menu berisi daftar aksi yang dapat dilakukan user
```bash
============================
----------HabitCLI----------
============================
1. Tambah habit
2. Hapus habit
3. Tandai habit selesai
4. Tambah progress habit
5. Lihat statistik hari ini
0. Keluar

Pilih menu: 
```
Jika input bukan angka atau tidak ada di daftar, app menampilkan "Pilihan tidak valid" lalu meminta input ulang.

### Aksi 1: Tambah Habit (UC1)
Disini user dapat menambah daftar habit
```bash
============================
----------HabitCLI----------
============================
Nama (0 untuk batal)                       :
Tipe target (1 Boolean, 2 Numerik, 0 batal): 
```
Jika user memilih Tipe 2, maka user harus melakukan input sekali lagi untuk menentukan target harian.
```bash
============================
----------HabitCLI----------
============================
Target harian (0 untuk batal)  :
```
Setelah data tersimpan, app menampilkan:
```bash
Habit Minum air berhasil ditambahkan
```

### Aksi 2: Hapus Habit (UC2)
Ditampilkan daftar habit dengan nomor urut (1, 2, 3, ...). Input user untuk menghapus habit adalah nomor habit pada daftar. Nomor selalu berurutan tanpa lubang, apa pun yang pernah dihapus sebelumnya. Memasukkan `0` membatalkan aksi dan kembali ke main menu.
```bash
============================
----------HabitCLI----------
============================
1   Minum air
2   Baca buku
.
.
.

Masukkan nomor habit yang ingin dihapus (0 untuk batal): 
```
Setelah memilih nomor, akan ada konfirmasi terakhir untuk user
```bash
.
.

Habit Minum air akan dihapus beserta seluruh catatannya (y/n): 
```
Jika user menjawab `y`, app menampilkan "Habit Minum air berhasil dihapus". Jika menjawab `n`, app menampilkan "Penghapusan dibatalkan" lalu kembali ke main menu.

### Aksi 3: Tandai Habit Selesai (UC3)
Hanya habit bertipe boolean yang ditampilkan, beserta status hari ini. Nomor mengikuti urutan pada daftar yang ditampilkan ini (hanya habit boolean), bukan nomor di daftar seluruh habit.
```bash
====================================
--------------HabitCLI--------------
====================================
Habit boolean hari ini (2026-12-12)

1   Baca buku        [ ] belum
2   Olahraga         [x] sudah

Masukkan nomor habit yang ditandai selesai (0 untuk batal): 
```
Setelah user memilih nomor, app menampilkan:
```bash
Habit Baca buku ditandai selesai
```

### Aksi 4: Tambah Progress Habit (UC4)
Hanya habit bertipe numerik yang ditampilkan, beserta progress hari ini. Nomor mengikuti urutan pada daftar yang ditampilkan ini (hanya habit numerik).
```bash
====================================
--------------HabitCLI--------------
====================================
Habit numerik hari ini (2026-12-12)

1   Minum air        3/8
2   Baca halaman     0/20

Masukkan nomor habit (0 untuk batal): 1
Masukkan nilai progress (0 batal)   : 2
```
Nilai yang dimasukkan **ditambahkan** ke progress hari ini. Setelah tersimpan, app menampilkan total terbaru:
```bash
Progress Minum air: 5/8
```
Progress boleh melebihi target (misalnya `10/8`). Ini bukan error, nilai tetap disimpan dan ditampilkan apa adanya.

### Aksi 5: Lihat Statistik Hari Ini (UC5)
App menampilkan status tiap habit untuk tanggal hari ini, diikuti ringkasan.
```bash
====================================
--------------HabitCLI--------------
====================================
Statistik hari ini (2026-12-12)

Minum air        5/8
Baca buku        Selesai
Olahraga         Belum
Baca halaman     20/20

Habit tercapai: 2 dari 4
```
Aturan tampilan:
- Habit boolean: `Selesai` atau `Belum`.
- Habit numerik: `progress/target`.
- Sebuah habit dihitung **tercapai** jika boolean sudah selesai, atau progress numerik >= target.
- Jika belum ada habit, app menampilkan "Belum ada habit".

### Aksi 0: Keluar
App menampilkan pesan penutup lalu berhenti.
```bash
Data tersimpan. Sampai jumpa!
```
Tidak ada proses penyimpanan tambahan saat keluar, karena data sudah disimpan setiap kali ada perubahan.

### Pembatalan Aksi
Pada setiap prompt isian (nama, tipe, target harian, nomor habit, dan nilai progress), user dapat memasukkan `0` untuk membatalkan aksi. App menampilkan "Aksi dibatalkan" lalu kembali ke main menu.

- `0` diperiksa lebih dulu sebelum aturan validasi lain, sehingga tidak pernah dianggap sebagai input yang salah.
- Pembatalan terjadi sebelum data diubah, sehingga `data.json` tidak berubah dan tidak ada data setengah jadi.
- Pada konfirmasi hapus, user membatalkan dengan menjawab `n` (bukan `0`).
- Di main menu, `0` berarti Keluar, bukan batal.
- Konsekuensinya, habit dengan nama persis "0" tidak dapat dibuat.

### Pesan Error
Jika input user tidak valid, akan muncul pesan error dan permintaan untuk mengisi ulang data.
```bash
====================================
--------------HabitCLI--------------
====================================
# Pesan error

# Input kembali data atau kembali ke main menu
```
Contohnya, untuk aksi ketika ingin menghapus habit yang nomornya tidak ada dalam daftar
```bash
====================================
--------------HabitCLI--------------
====================================
Habit tidak ditemukan!

Masukkan nomor habit yang ingin dihapus (0 untuk batal): 
```

Berikut pesan error untuk tiap data dan aksi selanjutnya dari App

| Data / Aksi | Pesan | Kondisi | Aksi selanjutnya |
|---|---|---|---|
| Menu utama | Pilihan tidak valid | Input bukan angka atau tidak ada di daftar menu | Input ulang |
| Nama | Nama habit tidak boleh kosong | User tidak menginput nama dan langsung menekan Enter | Input ulang nama |
| Nama | Habit sudah ada | Nama habit harus unik | Input ulang nama |
| Tipe | Pilihan tidak valid | Input bukan 1 atau 2 | Input ulang tipe |
| Target harian | Masukkan angka lebih dari 0 | Bukan angka atau negatif (`0` berarti batal) | Input ulang target |
| Nomor habit | Masukkan angka | Input bukan angka | Input ulang nomor |
| Nomor habit | Habit tidak ditemukan | Nomor negatif atau lebih besar dari jumlah habit pada daftar (`0` berarti batal, bukan error) | Input ulang nomor |
| Konfirmasi | Masukkan y atau n | Jawaban selain y atau n | Input ulang konfirmasi |
| Nilai progress | Masukkan angka lebih dari 0 | Bukan angka atau negatif (`0` berarti batal) | Input ulang nilai |
| Semua prompt isian | Aksi dibatalkan | User memasukkan `0` | Kembali ke main menu, data tidak berubah |
| Hapus habit / Statistik | Belum ada habit | Daftar habit kosong | Kembali ke main menu |
| Tandai selesai | Belum ada habit boolean | Tidak ada habit bertipe boolean | Kembali ke main menu |
| Tandai selesai | Habit sudah ditandai hari ini | Habit boolean sudah punya log hari ini | Kembali ke main menu |
| Tambah progress | Belum ada habit numerik | Tidak ada habit bertipe numerik | Kembali ke main menu |
| Hapus habit | Penghapusan dibatalkan | User menjawab `n` | Kembali ke main menu |
| Startup | Peringatan: `data.json` tidak dapat dibaca, file lama disimpan sebagai `data.json.bak` | File rusak | Lanjut dengan data kosong |
| Menyimpan | Gagal menyimpan data: `<alasan>` | Penulisan file gagal | Kembali ke main menu |

## Component Design
### Daftar Modul
| Komponen | Tugas | Requirement | Use case |
| -------- | ----- | ----------- | -------- |
|`storage`| baca dan tulis `data.json`, tangani file rusak, buat file jika belum ada |NFR-01 <br> NFR-02| UC5 (data rusak) |
|`habit_manager`|tambah dan hapus habit, buat id unik, hapus log milik habit yang dihapus|FR-01 <br> FR-02| UC1, UC2 |
|`tracker`| catat boolean selesai dan progress habit| FR-03 <br> FR-04| UC3, UC4 |
|`stats`| menghitung statistik habit harian| FR-05| UC5 |
|`validator`| memeriksa input sesuai aturan, mengembalikan hasil valid atau pesan error | NFR-03 <br> NFR-04 | UC6 |
|`menu`|tampilkan header, menu, daftar, statistik, pesan, dan membaca input (termasuk mengulang input sampai valid atau dibatalkan) | NFR-03 <br> NFR-04 <br> NFR-05 | semua UC |
|`main`| loop utama, memanggil handler untuk tiap pilihan menu, memuat dan menyimpan data | semua | semua UC |

`validator` dipisah dari `menu` karena UC6 adalah use case tersendiri dan aturannya dipakai oleh banyak aksi. Selain itu, fungsi validasi menjadi mudah diuji tanpa mengetik di terminal.

### Struktur direktori `src/`
```
src/
├── main.py           # loop utama dan handler tiap menu
├── storage.py
├── habit_manager.py
├── tracker.py
├── stats.py
├── validator.py
└── menu.py
```
Path `data.json` dihitung dari lokasi `storage.py`, bukan dari folder tempat app dijalankan, supaya data yang sama terbaca di mana pun app dijalankan.

### Daftar Fungsi atau Kelas
Design Strategy untuk membangun HabitCLI adalah Function-Oriented, karena akan ada beberapa fungsi yang sama untuk dipanggil di menu-menu yang berbeda.

Data dimuat sekali ke dalam sebuah `dict` (`data`) dan dioper sebagai parameter ke fungsi-fungsi. Tanggal hari ini juga dioper sebagai parameter (`today`, string `YYYY-MM-DD`, diambil dari `datetime.date.today().isoformat()` di `main` setiap kali user menjalankan aksi), bukan dihitung di dalam fungsi, agar mudah diuji.

<br>

**`storage.py`**

| Fungsi | Keterangan |
|---|---|
| `load_data() -> (dict, str\|None)` | Membaca `data.json`. Mengembalikan data dan pesan peringatan (`None` jika tidak ada masalah). Menangani file tidak ada, kosong, dan rusak |
| `save_data(data) -> (bool, str\|None)` | Menulis `data` ke `data.json`. Mengembalikan status berhasil dan alasan jika gagal |
| `empty_data() -> dict` | Mengembalikan `{"last_id": 0, "habits": [], "logs": []}` |
| `is_valid_structure(data) -> bool` | Memeriksa struktur `data` sesuai skema |

<br>

**`habit_manager.py`**

| Fungsi | Keterangan |
|---|---|
| `add_habit(data, name, habit_type, target=None) -> dict` | Membuat habit baru dengan id dari `last_id`, mengembalikan habit tersebut |
| `delete_habit(data, habit_id) -> dict` | Menghapus habit dan semua log miliknya, mengembalikan habit yang dihapus |
| `get_habit(data, habit_id) -> dict\|None` | Mencari habit berdasarkan id |
| `list_habits(data, habit_type=None) -> list` | Semua habit, atau hanya yang bertipe tertentu |
| `name_exists(data, name) -> bool` | Cek nama duplikat (tanpa membedakan huruf besar dan kecil) |

<br>

**`tracker.py`**

| Fungsi | Keterangan |
|---|---|
| `is_done(data, habit_id, today) -> bool` | Apakah habit boolean sudah ditandai hari ini |
| `mark_done(data, habit_id, today) -> None` | Menambah log `true` untuk habit boolean |
| `get_progress(data, habit_id, today) -> int` | Progress numerik hari ini (0 jika belum ada log) |
| `add_progress(data, habit_id, value, today) -> int` | Menambah `value` ke progress hari ini (tanpa batas target), mengembalikan total baru |

<br>

**`stats.py`**

| Fungsi | Keterangan |
|---|---|
| `build_daily_stats(data, today) -> list[dict]` | Satu entri per habit: nama, tipe, status atau progress, target, dan apakah tercapai (boolean selesai, atau progress >= target) |
| `count_achieved(stats) -> (int, int)` | Jumlah habit tercapai dan jumlah seluruh habit |

<br>

**`validator.py`**

Setiap fungsi mengembalikan `(True, nilai_terkonversi)` jika valid, atau `(False, pesan_error)` jika tidak. Input `0` sebagai perintah batal tidak sampai ke fungsi-fungsi ini karena sudah ditangani lebih dulu oleh `ask_valid`.

| Fungsi | Aturan |
|---|---|
| `validate_menu_choice(text, valid_options)` | Angka dan ada di daftar menu |
| `validate_name(text, data)` | Tidak kosong dan tidak duplikat |
| `validate_type_choice(text)` | Hanya `1` atau `2` |
| `validate_positive_int(text)` | Angka bulat > 0 (target dan progress) |
| `validate_list_number(text, count)` | Angka bulat antara 1 dan `count` (jumlah habit pada daftar yang ditampilkan) |
| `validate_yes_no(text)` | Hanya `y` atau `n` |

<br>

**`menu.py`**

| Fungsi | Keterangan |
|---|---|
| `print_header()` | Mencetak header HabitCLI |
| `print_main_menu()` | Mencetak daftar menu |
| `print_habit_list(habits, today, data)` | Mencetak daftar habit dengan nomor urut 1..N, dengan status atau progress jika ada |
| `print_stats(stats, achieved, total)` | Mencetak statistik harian |
| `print_message(text)` / `print_error(text)` | Mencetak pesan sukses atau pesan error |
| `ask(prompt) -> str` | Membaca input dari user |
| `ask_valid(prompt, validate_fn, allow_cancel=True) -> value\|CANCEL` | Mengulang `ask` dan menampilkan pesan error sampai input valid. Jika `allow_cancel` bernilai `True` dan user memasukkan `0`, langsung mengembalikan `CANCEL` tanpa menjalankan validasi. Untuk main menu dipakai `allow_cancel=False` karena `0` berarti Keluar |
| `wait_enter()` | Menunggu Enter sebelum kembali ke main menu |

<br>

**`main.py`**

| Fungsi | Keterangan |
|---|---|
| `main()` | Memuat data, menampilkan peringatan jika ada, menjalankan loop menu |
| `handle_add_habit(data)` | Alur UC1 |
| `handle_delete_habit(data)` | Alur UC2 |
| `handle_mark_done(data, today)` | Alur UC3 |
| `handle_add_progress(data, today)` | Alur UC4 |
| `handle_daily_stats(data, today)` | Alur UC5 |

Pemetaan nomor ke id: setiap handler yang meminta nomor habit (UC2, UC3, UC4) membuat daftar `habits = list_habits(...)`, menampilkannya dengan nomor urut, lalu mengubah nomor valid `n` menjadi habit lewat `habits[n - 1]`. Id habit itu (`habit["id"]`) yang dioper ke `delete_habit`, `mark_done`, atau `add_progress`.

Pembatalan: jika `ask_valid` mengembalikan `CANCEL`, handler menampilkan "Aksi dibatalkan" dan langsung kembali ke main menu. Fungsi yang mengubah data (`add_habit`, `delete_habit`, `mark_done`, `add_progress`) dan `save_data` hanya dipanggil setelah semua input terkumpul, sehingga pembatalan tidak meninggalkan perubahan apa pun.

<br>
Keterkaitan use case dengan fungsi:

| Use case | Handler | Fungsi yang dipakai |
|---|---|---|
| UC1 Tambah Habit | `handle_add_habit` | `validate_name`, `validate_type_choice`, `validate_positive_int`, `add_habit`, `save_data` |
| UC2 Hapus Habit | `handle_delete_habit` | `list_habits`, `validate_list_number`, `validate_yes_no`, `delete_habit`, `save_data` |
| UC3 Tandai Habit Selesai | `handle_mark_done` | `list_habits("boolean")`, `is_done`, `validate_list_number`, `mark_done`, `save_data` |
| UC4 Tambah Progress | `handle_add_progress` | `list_habits("numeric")`, `validate_list_number`, `validate_positive_int`, `add_progress`, `save_data` |
| UC5 Lihat Statistik | `handle_daily_stats` | `build_daily_stats`, `count_achieved`, `print_stats` |
| UC6 Validasi Input | semua `ask_valid` | semua fungsi di `validator.py` |

## Architectural Design
Struktur aplikasi dibagi menjadi tiga lapisan: lapisan tampilan (`menu`), lapisan logika (`habit_manager`, `tracker`, `stats`, `validator`), dan lapisan penyimpanan (`storage`). `main` menghubungkan ketiganya.

```
+--------+  ketik / lihat   +----------+
|  User  | <--------------> |   menu   |
+--------+     terminal     +----+-----+
                                 ^
                                 | tampil & baca input
                                 |
                          +------+------+
                          |    main     |
                          | loop utama  |
                          | + handler   |
                          +--+--+--+--+-+
                             |  |  |  |
          +------------------+  |  |  +-------------------+
          |                     |  |                      |
          v                     v  v                      v
   +-------------+   +----------------+ +---------+  +-----------+
   |  validator  |   | habit_manager  | | tracker |  |   stats   |
   +-------------+   +--------+-------+ +----+----+  +-----+-----+
                              |              |             |
                              +------+-------+-------------+
                                     | mengubah / membaca
                                     v
                              +--------------+
                              | data (dict   |
                              |  di memori)  |
                              +------+-------+
                                     ^
                                     | load saat start,
                                     | save setelah ada perubahan
                              +------+-------+      +-----------+
                              |   storage    | <--> | data.json |
                              +--------------+      +-----------+
```
<br>
Aturan hubungan antar modul:

| Modul | Boleh memakai | Tidak boleh |
|---|---|---|
| `menu` | hanya modul bawaan Python | membaca atau menulis file, mengubah `data` |
| `validator` | `habit_manager.name_exists` | `print`, `input`, akses file |
| `habit_manager`, `tracker`, `stats` | struktur `data` yang dioper sebagai parameter | `print`, `input`, akses file |
| `storage` | modul `json` dan `os` / `pathlib` | `print`, `input` |
| `main` | semua modul di atas | menulis file langsung |

Hanya `storage` yang menyentuh `data.json`, dan hanya `menu` yang berinteraksi langsung dengan terminal. Dengan begini, perubahan format file hanya memengaruhi `storage`, dan logika bisa diuji tanpa terminal.

### Alur utama aplikasi
1. `main()` memanggil `load_data()`. Jika ada peringatan (file rusak), tampilkan.
2. Tampilkan main menu, lalu baca pilihan dengan `ask_valid(..., allow_cancel=False)`.
3. Hitung `today` dari tanggal sistem, lalu panggil handler sesuai pilihan (1 sampai 5).
4. Jika handler mengubah data, panggil `save_data()`. Jika gagal, tampilkan pesan error. Jika user membatalkan aksi (`0`), tidak ada data yang diubah.
5. Tampilkan hasil, tunggu Enter, lalu kembali ke langkah 2.
6. Jika pilihan `0`, tampilkan pesan penutup lalu hentikan app.

### Contoh alur: Tambah Progress (UC4)
```
User            menu         main            validator      tracker        storage
 |  pilih 4      |            |                |              |              |
 |-------------->|----------->| list_habits("numeric")        |              |
 |               |<-- daftar -|  (nomor urut 1..N)            |              |
 | nomor = 1     |            |-- validate_list_number -->    |              |
 |               |            | habit = habits[0] -> id habit |              |
 | nilai = 2     |            |-- validate_positive_int ->    |              |
 |               |            |-- add_progress(data, habit["id"], 2, today) ->|
 |               |            |<---------------- total = 5 ---|              |
 |               |            |-- save_data(data) ----------------------->   |
 |<-- "Progress Minum air: 5/8"                                              |
```
Jika di langkah mana pun user memasukkan `0`, `ask_valid` mengembalikan `CANCEL`, handler menampilkan "Aksi dibatalkan", dan `add_progress` serta `save_data` tidak dipanggil.

## Konflik dan Saran Perbaikan

Bagian ini berisi hal-hal yang ditemukan saat menyusun desain. **Konflik** adalah ketidaksesuaian antar dokumen yang perlu diputuskan tim. **Saran** adalah celah atau perbaikan yang tidak mengubah keputusan yang sudah ada.

### Konflik antar dokumen

- [x] **K1. Jumlah menu: desain awal vs use case.** Desain awal hanya punya 4 menu dengan satu menu "Update progress habit", sedangkan use case memisahkan "Tandai habit selesai" (UC3) dan "Tambah progress" (UC4). *Keputusan tim:* tetap 2 menu terpisah sesuai use case, jadi desain ini memakai 5 menu dan tidak ada yang perlu diubah.
- [x] **K2. Satuan habit numerik tidak ada di requirement dan use case.** Data design sempat meminta target harian dan satuan, tetapi FR-01, UC1, dan UC4 tidak menyebut satuan. *Keputusan tim:* habit numerik tidak memakai satuan di versi ini. Jika ada waktu, bisa ditambahkan belakangan sebagai field opsional `unit`, satu prompt di UC1, dan perubahan tampilan.
- [x] **K3. "Nomor habit" vs "id habit".** Selesai: user memilih habit lewat **nomor urut** pada daftar, sedangkan id hanya dipakai internal. Kata "nomor habit" di UC2, UC3, dan UC4 sudah sesuai, jadi use case tidak perlu diubah.
- [x] **K4. Counter id dimulai dari 0, tetapi contoh data memakai id 1.** Selesai: `last_id` dimulai dari 0 dan habit pertama mendapat id 1. Karena id tidak ditampilkan ke user, ini tidak memengaruhi tampilan maupun opsi batal `0`.
- [x] **K5. NFR-03 dan NFR-04 tumpang tindih.** Selesai: NFR-03 kini hanya tentang menu bernomor, sedangkan penolakan input tidak valid ada di NFR-04.
- [ ] **K6. Cakupan UC6 lebih sempit dari kebutuhan.** UC6 dan diagram hanya menyebut dipanggil oleh UC1 dan UC4, padahal UC2 dan UC3 juga memvalidasi nomor habit, dan semua aksi memvalidasi pilihan menu. UC6 juga belum memuat aturan konfirmasi y/n. Usul: hubungkan UC6 dengan UC2 dan UC3 di diagram, tambahkan aturan y/n, dan perbarui kalimat "dipanggil oleh". *File terkait:* `use_cases.md`, `use_case_diagram.jpg`.
- [x] **K7. Penanganan `data.json` rusak hanya ada di UC5.** Selesai: perilaku file rusak (cadangan ke `data.json.bak`, lanjut dengan data kosong) sudah dimasukkan ke use case sebagai kondisi awal. NFR-02 tetap singkat ("aplikasi tidak crash"), dan rincian caranya ada di bagian "Keadaan ketika file bermasalah".
- [ ] **K8. Penamaan tidak seragam.** Diagram memakai "UC04 Menambah Proses Habit Numerik" sedangkan `use_cases.md` memakai "UC4: Tambah Progress Habit Numerik" ("Proses" vs "Progress"). Diagram juga memakai aktor "Pengguna" sedangkan teks memakai "User", dan penomoran UC01 vs UC1. Sebaiknya diseragamkan. *File terkait:* `use_case_diagram.jpg`, `use_cases.md`.
- [x] **K9. `01_plan.md` menjanjikan riwayat, requirement tidak memuatnya.** Selesai: "riwayat" pada plan dimaksudkan sebagai riwayat hari ini, yaitu statistik harian (FR-05), sehingga tidak perlu requirement baru.

### Saran perbaikan

- [ ] **S1. Definisikan "tercapai" untuk habit numerik.** UC5 menampilkan "jumlah habit yang tercapai" tanpa definisi. Desain ini memakai progress >= target (lihat Aksi 5). *Tersisa:* pastikan UC5 memuat definisi ini. *File terkait:* `use_cases.md`.
- [ ] **S2. Tegaskan bahwa progress boleh melebihi target.** FR-04 dan desain sudah memuatnya (contoh `10/8`). *Tersisa:* tambahkan alternative flow di UC4 ("total melebihi target: tetap disimpan dan ditampilkan, bukan error"). *File terkait:* `use_cases.md`.
- [x] **S3. Definisikan "hari ini".** Selesai: catatan di `02_requirements.md` menyebut "hari ini" adalah tanggal pada jam sistem lokal dan ditentukan ulang setiap aksi. Desain mengikutinya (`today` dihitung di `main` pada setiap aksi).
- [ ] **S4. Aturan nama.** Desain ini membuang spasi di awal dan akhir nama dan menganggap "Baca Buku" dan "baca buku" sebagai nama yang sama. Tambahkan ke aturan UC6 agar konsisten saat pengujian. *File terkait:* `use_cases.md`.
- [ ] **S5. Opsi batal (`0`) di semua prompt.** Memasukkan `0` pada prompt mana pun (nama, tipe, target, nomor habit, nilai progress) membatalkan aksi dan kembali ke main menu tanpa mengubah data. Sudah ada di desain (bagian "Pembatalan Aksi") dan NFR-05. *Tersisa di use case:* tambahkan alternative flow "Aksi dibatalkan" di UC1 sampai UC4, ubah wrong input target (UC1) dan nilai progress (UC4) dari "bukan angka, negatif, atau nol" menjadi "bukan angka atau negatif" (nol sekarang berarti batal), dan tambahkan aturan di UC6 bahwa `0` diperiksa lebih dulu sebelum aturan lain. *File terkait:* `use_cases.md`.
- [ ] **S6. Pesan yang belum didefinisikan di use case.** Pesan untuk menu utama yang tidak valid, "Masukkan y atau n", "Penghapusan dibatalkan", "Aksi dibatalkan", dan "Gagal menyimpan data" dibuat dalam desain ini. Tambahkan ke use case agar test case di `05_testing.md` punya acuan yang sama. *File terkait:* `use_cases.md`, `05_testing.md`.
- [ ] **S7. Ctrl+C dan akhir input (EOF).** Jika user menekan Ctrl+C atau input ditutup, Python akan menampilkan error panjang. Usul: tangkap `KeyboardInterrupt` dan `EOFError` di `main()` dan keluar dengan rapi, selaras dengan semangat NFR-02 dan NFR-04. *File terkait:* `04_design.md`, kode `main.py`.
- [ ] **S8. Perjelas arti "nomor habit" di use case.** Karena UC3 dan UC4 hanya menampilkan habit boolean atau numerik, nomornya mengacu pada daftar yang sedang ditampilkan (bukan daftar seluruh habit). Tambahkan satu kalimat ini di UC2, UC3, dan UC4. *File terkait:* `use_cases.md`.