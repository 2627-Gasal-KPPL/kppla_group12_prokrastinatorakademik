# Testing: HabitCLI

Dokumen ini berisi rencana pengujian HabitCLI: kondisi awal data, daftar test case beserta expected result, dan tabel untuk mencatat hasil pengujian (Actual result dan Result).

## Pendekatan

Pengujian bersifat **black-box**. Test case diturunkan dari requirements (`02_requirements.md`), use case (`03_use_case/use_cases.md`), dan design (`04_design.md`) tanpa melihat kode. Teknik yang dipakai:

- **Requirements-based**: setiap FR dan NFR punya minimal satu test case (lihat tabel keterlacakan di bagian akhir).
- **Equivalence partitioning**: input dibagi menjadi kelompok valid dan tidak valid (kosong, teks, desimal, negatif), lalu satu wakil tiap kelompok diuji.
- **Boundary value analysis**: nilai di batas diuji, misalnya target dan progress `1`, nomor pertama dan terakhir pada daftar, serta nomor `jumlah habit + 1`.

## Informasi Pengujian

| Item | Isi |
|---|---|
| Penguji | Tri Zuyyina|
| Tanggal pengujian | 14 Desember, 2026|
| Commit atau versi kode | b4e86ba (13 Desember 2026) |
| Sistem operasi | Windows |
| Versi Python | 3.12.8 |

## Cara Menjalankan

1. Jalankan aplikasi dengan `python src/main.py` (Python 3.8 atau lebih baru).
2. Siapkan kondisi awal data sesuai kolom **Precondition** (lihat bagian Kondisi Awal Data). Untuk D0, hapus `data.json` dan `data.json.bak`. Untuk kondisi lain, salin isinya ke `data.json` di folder utama proyek sebelum menjalankan app.
3. Ikuti kolom **Input / langkah** secara berurutan. Tanda `→` memisahkan jawaban pada tiap prompt. Tulisan "Menu `N`" berarti mengetik `N` pada prompt "Pilih menu: " lalu Enter. "(langsung Enter)" berarti menekan Enter tanpa mengetik apa pun.
4. Bandingkan hasilnya dengan **Expected result**. Tulis apa yang benar-benar terjadi pada kolom **Actual result**, termasuk isi `data.json` jika diminta, lalu isi **Result** dengan `Pass` atau `Fail`.
5. Test yang `Fail` diperbaiki lalu dijalankan ulang, hasilnya dicatat pada bagian Run 2.
6. Kembalikan data ke kondisi awal sebelum test berikutnya, kecuali test tersebut menyebut hasil test sebelumnya.

Pada semua test, "kembali ke main menu" berarti app menunggu Enter lalu menampilkan main menu. "Tanggal hari ini" mengikuti jam sistem dengan format `YYYY-MM-DD`.

## Kondisi Awal Data

Pada contoh di bawah, ganti `HARI_INI` dengan tanggal hari ini dan `KEMARIN` dengan tanggal sehari sebelumnya, keduanya berformat `YYYY-MM-DD`.

| Kode | Kondisi |
|---|---|
| D0 | Belum ada habit: `data.json` tidak ada |
| D1 | 4 habit tanpa log (lihat di bawah) |
| D2 | D1 ditambah log hari ini: Minum air 5, Baca buku selesai, Baca halaman 20 |
| D3 | Hanya habit boolean: Baca buku (id 1) dan Olahraga (id 2), tanpa log |
| D4 | Hanya habit numerik: Minum air (id 1, target 8) dan Baca halaman (id 2, target 20), tanpa log |
| D5 | D1 ditambah log kemarin saja: Minum air 5 dan Baca buku selesai |

**D1**
```json
{
  "last_id": 4,
  "habits": [
    {"id": 1, "name": "Minum air", "type": "numeric", "target": 8},
    {"id": 2, "name": "Baca buku", "type": "boolean"},
    {"id": 3, "name": "Olahraga", "type": "boolean"},
    {"id": 4, "name": "Baca halaman", "type": "numeric", "target": 20}
  ],
  "logs": []
}
```

**D2** (sama dengan D1, bagian `logs` diganti)
```json
  "logs": [
    {"habit_id": 1, "date": "HARI_INI", "value": 5},
    {"habit_id": 2, "date": "HARI_INI", "value": true},
    {"habit_id": 4, "date": "HARI_INI", "value": 20}
  ]
```

**D3**
```json
{
  "last_id": 2,
  "habits": [
    {"id": 1, "name": "Baca buku", "type": "boolean"},
    {"id": 2, "name": "Olahraga", "type": "boolean"}
  ],
  "logs": []
}
```

**D4**
```json
{
  "last_id": 2,
  "habits": [
    {"id": 1, "name": "Minum air", "type": "numeric", "target": 8},
    {"id": 2, "name": "Baca halaman", "type": "numeric", "target": 20}
  ],
  "logs": []
}
```

**D5** (sama dengan D1, bagian `logs` diganti)
```json
  "logs": [
    {"habit_id": 1, "date": "KEMARIN", "value": 5},
    {"habit_id": 2, "date": "KEMARIN", "value": true}
  ]
```

## Test Cases (Run 1)

### UC1: Tambah Habit (FR-01)

| ID | Req | Deskripsi | Precondition | Input / langkah | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|---|
| TC-ADD-01 | FR-01, NFR-01 | Tambah habit boolean yang valid | D0 | Menu `1` → Nama `Baca buku` → Tipe `1` | Muncul "Habit Baca buku berhasil ditambahkan" lalu kembali ke main menu setelah Enter.<br>`data.json` berisi 1 habit: id 1, name "Baca buku", type "boolean", tanpa field `target`; `last_id` = 1 | Muncul "Habit Baca buku berhasil ditambahkan" lalu kembali ke main menu setelah Enter.<br>`data.json` berisi 1 habit: id 1, name "Baca buku", type "boolean", tanpa field `target`; `last_id` = 1 | Pass |
| TC-ADD-02 | FR-01, NFR-01 | Tambah habit numerik yang valid | D0 | Menu `1` → Nama `Minum air` → Tipe `2` → Target `8` | Muncul "Habit Minum air berhasil ditambahkan".<br>`data.json` berisi habit id 1, name "Minum air", type "numeric", target 8 | Muncul "Habit Minum air berhasil ditambahkan".<br>`data.json` berisi habit id 1, name "Minum air", type "numeric", target 8 |Pass |
| TC-ADD-03 | FR-01 | Spasi di awal dan akhir nama dibuang | D0 | Menu `1` → Nama `   Olahraga   ` (3 spasi di awal dan akhir) → Tipe `1` | Muncul "Habit Olahraga berhasil ditambahkan".<br>Nama tersimpan di `data.json` sebagai "Olahraga" tanpa spasi tepi | Muncul "Habit Olahraga berhasil ditambahkan".<br>Nama tersimpan di `data.json` sebagai "Olahraga" tanpa spasi tepi | Pass |
| TC-ADD-04 | FR-01 | Habit baru mendapat id berikutnya, habit lama tidak berubah | D1 | Menu `1` → Nama `Jurnal` → Tipe `1` | Muncul "Habit Jurnal berhasil ditambahkan".<br>Habit baru berid 5 dan `last_id` = 5. Empat habit lama (id 1 sampai 4) tidak berubah | Menampilkan "Habit Jurnal berhasil ditambahkan". Di `data.json`, habit baru mendapat `id`: 5 dengan `last_id`: 5, sedangkan 4 habit lama (`id` 1-4) tetap utuh. | Pass |
| TC-ADD-05 | FR-01, NFR-04 | Tolak nama kosong | D0 | Menu `1` → Nama (langsung Enter) → Nama `Baca buku` → Tipe `1` | Muncul "Nama habit tidak boleh kosong" dan prompt nama diulang. Setelah nama valid, muncul "Habit Baca buku berhasil ditambahkan" | Muncul "Nama habit tidak boleh kosong" dan prompt nama diulang. Setelah nama valid, muncul "Habit Baca buku berhasil ditambahkan" | Pass |
| TC-ADD-06 | FR-01, NFR-04 | Tolak nama yang hanya berisi spasi | D0 | Menu `1` → Nama `     ` (5 spasi) → Nama `0` | Muncul "Nama habit tidak boleh kosong" dan prompt nama diulang. Setelah `0` muncul "Aksi dibatalkan". Tidak ada habit yang dibuat | Muncul "Nama habit tidak boleh kosong" dan prompt nama diulang. Setelah `0` muncul "Aksi dibatalkan". Tidak ada habit yang dibuat | Pass |
| TC-ADD-07 | FR-01, NFR-04 | Tolak nama yang sama persis dengan habit yang ada | D1 | Menu `1` → Nama `Minum air` → Nama `0` | Muncul "Habit sudah ada" dan prompt nama diulang. Setelah `0` muncul "Aksi dibatalkan". `data.json` tetap berisi 4 habit | Muncul "Habit sudah ada" dan prompt nama diulang. Setelah `0` muncul "Aksi dibatalkan". `data.json` tetap berisi 4 habit | Pass |
| TC-ADD-08 | FR-01, NFR-04 | Nama duplikat dengan huruf besar/kecil dan spasi berbeda dianggap sama | D1 | Menu `1` → Nama `  minum AIR  ` → Nama `0` | Muncul "Habit sudah ada" dan prompt nama diulang. Setelah `0` muncul "Aksi dibatalkan". `data.json` tetap berisi 4 habit | Muncul "Habit sudah ada" dan prompt nama diulang. Setelah `0` muncul "Aksi dibatalkan". `data.json` tetap berisi 4 habit | Pass |
| TC-ADD-09 | FR-01, NFR-04 | Tolak tipe habit di luar 1 dan 2 (angka 3) | D0 | Menu `1` → Nama `Baca buku` → Tipe `3` → Tipe `1` | Muncul "Pilihan tidak valid" dan prompt tipe diulang. Setelah `1`, muncul "Habit Baca buku berhasil ditambahkan" | Muncul "Pilihan tidak valid" dan prompt tipe diulang. Setelah `1`, muncul "Habit Baca buku berhasil ditambahkan" | Pass |
| TC-ADD-10 | FR-01, NFR-04 | Tolak tipe habit berupa teks | D0 | Menu `1` → Nama `Baca buku` → Tipe `abc` → Tipe `1` | Muncul "Pilihan tidak valid" dan prompt tipe diulang. App tidak crash. Setelah `1`, habit tersimpan | Muncul "Pilihan tidak valid" dan prompt tipe diulang. App tidak crash. Setelah `1`, habit tersimpan | Pass |
| TC-ADD-11 | FR-01, NFR-04 | Tolak tipe habit kosong | D0 | Menu `1` → Nama `Baca buku` → Tipe (langsung Enter) → Tipe `1` | Muncul "Pilihan tidak valid" dan prompt tipe diulang. Setelah `1`, habit tersimpan | Muncul "Pilihan tidak valid" dan prompt tipe diulang. Setelah `1`, habit tersimpan | Pass |
| TC-ADD-12 | FR-01, NFR-04 | Tolak target negatif | D0 | Menu `1` → Nama `Minum air` → Tipe `2` → Target `-5` → Target `8` | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. Setelah `8`, habit tersimpan dengan target 8 | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. Setelah `8`, habit tersimpan dengan target 8 | Pass |
| TC-ADD-13 | FR-01, NFR-04 | Tolak target berupa teks | D0 | Menu `1` → Nama `Minum air` → Tipe `2` → Target `abc` → Target `8` | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. App tidak crash. Setelah `8`, habit tersimpan | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. App tidak crash. Setelah `8`, habit tersimpan | Pass |
| TC-ADD-14 | FR-01, NFR-04 | Tolak target desimal | D0 | Menu `1` → Nama `Minum air` → Tipe `2` → Target `2.5` → Target `8` | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. Setelah `8`, habit tersimpan | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. Setelah `8`, habit tersimpan | Pass |
| TC-ADD-15 | FR-01, NFR-04 | Tolak target kosong | D0 | Menu `1` → Nama `Minum air` → Tipe `2` → Target (langsung Enter) → Target `8` | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. Setelah `8`, habit tersimpan | Muncul "Masukkan angka lebih dari 0" dan prompt target diulang. Setelah `8`, habit tersimpan | Pass |
| TC-ADD-16 | FR-01 | Batas bawah target yang valid (1) | D0 | Menu `1` → Nama `Minum obat` → Tipe `2` → Target `1` | Muncul "Habit Minum obat berhasil ditambahkan". `data.json` menyimpan target 1 | Muncul "Habit Minum obat berhasil ditambahkan". `data.json` menyimpan target 1 | Pass |
| TC-ADD-17 | FR-01 | Target bernilai sangat besar | D0 | Menu `1` → Nama `Langkah kaki` → Tipe `2` → Target `1000000` | Muncul "Habit Langkah kaki berhasil ditambahkan". `data.json` menyimpan target 1000000 | Muncul "Habit Langkah kaki berhasil ditambahkan". `data.json` menyimpan target 1000000 | Pass |
| TC-ADD-18 | FR-01, NFR-05 | Batalkan di prompt nama | D0 | Menu `1` → Nama `0` | Muncul "Aksi dibatalkan" dan kembali ke main menu. Tidak ada habit yang dibuat dan `data.json` tidak berubah (habit bernama persis "0" memang tidak dapat dibuat) | Muncul "Aksi dibatalkan" dan kembali ke main menu. Tidak ada habit yang dibuat dan `data.json` tidak berubah (habit bernama persis "0" memang tidak dapat dibuat) | Pass |
| TC-ADD-19 | FR-01, NFR-05 | Batalkan di prompt tipe | D0 | Menu `1` → Nama `Baca buku` → Tipe `0` | Muncul "Aksi dibatalkan" dan kembali ke main menu. Habit "Baca buku" tidak dibuat dan `data.json` tidak berubah | Muncul "Aksi dibatalkan" dan kembali ke main menu. Habit "Baca buku" tidak dibuat dan `data.json` tidak berubah | Pass |
| TC-ADD-20 | FR-01, NFR-05 | Batalkan di prompt target | D0 | Menu `1` → Nama `Minum air` → Tipe `2` → Target `0` | Muncul "Aksi dibatalkan" dan kembali ke main menu. Habit "Minum air" tidak dibuat dan `data.json` tidak berubah | Muncul "Aksi dibatalkan" dan kembali ke main menu. Habit "Minum air" tidak dibuat dan `data.json` tidak berubah | Pass|

### UC2: Hapus Habit (FR-02)

| ID | Req | Deskripsi | Precondition | Input / langkah | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|---|
| TC-DEL-01 | FR-02, NFR-01 | Hapus habit dengan konfirmasi y (nomor tengah) | D1 | Menu `2` → Nomor `2` → Konfirmasi `y` | Daftar tampil bernomor: 1 Minum air, 2 Baca buku, 3 Olahraga, 4 Baca halaman.<br>Muncul "Habit Baca buku akan dihapus beserta seluruh catatannya (y/n)", lalu setelah `y` muncul "Habit Baca buku berhasil dihapus".<br>`data.json` berisi 3 habit dengan id 1, 3, 4 (id tidak berubah) | Daftar tampil bernomor: 1 Minum air, 2 Baca buku, 3 Olahraga, 4 Baca halaman.<br>Muncul "Habit Baca buku akan dihapus beserta seluruh catatannya (y/n)", lalu setelah `y` muncul "Habit Baca buku berhasil dihapus".<br>`data.json` berisi 3 habit dengan id 1, 3, 4 (id tidak berubah) | Pass |
| TC-DEL-02 | FR-02 | Hapus habit pada batas bawah daftar (nomor 1) | D1 | Menu `2` → Nomor `1` → Konfirmasi `y` | Muncul "Habit Minum air berhasil dihapus". Habit yang tersisa: Baca buku, Olahraga, Baca halaman | Muncul "Habit Minum air berhasil dihapus". Habit yang tersisa: Baca buku, Olahraga, Baca halaman | Pass |
| TC-DEL-03 | FR-02 | Hapus habit pada batas atas daftar (nomor 4) | D1 | Menu `2` → Nomor `4` → Konfirmasi `y` | Muncul "Habit Baca halaman berhasil dihapus". Habit yang tersisa: Minum air, Baca buku, Olahraga | Muncul "Habit Baca halaman berhasil dihapus". Habit yang tersisa: Minum air, Baca buku, Olahraga |Pass |
| TC-DEL-04 | FR-02 | Log milik habit ikut terhapus dan tidak muncul di statistik | D2 | Menu `2` → Nomor `1` → Konfirmasi `y`, lalu pilih menu `5` | Muncul "Habit Minum air berhasil dihapus". `data.json` tidak lagi memuat log dengan habit_id 1.<br>Statistik: Baca buku Selesai, Olahraga Belum, Baca halaman 20/20 dan "Habit tercapai: 2 dari 3". Minum air tidak tampil | Muncul "Habit Minum air berhasil dihapus". `data.json` tidak lagi memuat log dengan habit_id 1.<br>Statistik: Baca buku Selesai, Olahraga Belum, Baca halaman 20/20 dan "Habit tercapai: 2 dari 3". Minum air tidak tampil | Pass |
| TC-DEL-05 | FR-02 | Nomor pada daftar tetap berurutan tanpa lubang setelah ada yang dihapus | D1 | Menu `2` → Nomor `2` → `y`. Pilih menu `2` lagi, lihat daftar, lalu masukkan `0` | Daftar kedua: 1 Minum air, 2 Olahraga, 3 Baca halaman (tanpa nomor yang loncat). Setelah `0` muncul "Aksi dibatalkan".<br>Di `data.json` id habit tidak diubah (1, 3, 4) | Daftar kedua: 1 Minum air, 2 Olahraga, 3 Baca halaman (tanpa nomor yang loncat). Setelah `0` muncul "Aksi dibatalkan".<br>Di `data.json` id habit tidak diubah (1, 3, 4) |Pass |
| TC-DEL-06 | FR-02 | Id habit yang sudah dihapus tidak dipakai ulang | D1 | Menu `2` → Nomor `4` → `y`. Lalu menu `1` → Nama `Jurnal` → Tipe `1` | Habit Jurnal mendapat id 5 dan `last_id` = 5 (bukan 4) | Habit Jurnal mendapat id 5 dan `last_id` = 5 (bukan 4) | Pass |
| TC-DEL-07 | FR-02, NFR-05 | Batalkan penghapusan dengan menjawab n | D2 | Menu `2` → Nomor `1` → Konfirmasi `n` | Muncul "Penghapusan dibatalkan" dan kembali ke main menu. `data.json` tidak berubah (4 habit dan 3 log tetap ada) | Muncul "Penghapusan dibatalkan" dan kembali ke main menu. `data.json` tidak berubah (4 habit dan 3 log tetap ada) | Pass |
| TC-DEL-08 | FR-02, NFR-04 | Tolak konfirmasi selain y dan n | D1 | Menu `2` → Nomor `1` → Konfirmasi `x` → Konfirmasi `n` | Muncul "Masukkan y atau n" dan prompt konfirmasi diulang. Setelah `n` muncul "Penghapusan dibatalkan". `data.json` tidak berubah | Muncul "Masukkan y atau n" dan prompt konfirmasi diulang. Setelah `n` muncul "Penghapusan dibatalkan". `data.json` tidak berubah | Pass |
| TC-DEL-09 | FR-02, NFR-04 | Hapus saat belum ada habit | D0 | Menu `2` | Muncul "Belum ada habit" dan kembali ke main menu setelah Enter. Tidak ada prompt nomor | Muncul "Belum ada habit" dan kembali ke main menu setelah Enter. Tidak ada prompt nomor | Pass |
| TC-DEL-10 | FR-02, NFR-04 | Tolak nomor di atas batas (jumlah habit + 1) | D1 | Menu `2` → Nomor `5` → Nomor `0` | Muncul "Habit tidak ditemukan" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan". `data.json` tidak berubah | Muncul "Habit tidak ditemukan" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan". `data.json` tidak berubah | Pass |
| TC-DEL-11 | FR-02, NFR-04 | Tolak nomor negatif | D1 | Menu `2` → Nomor `-1` → Nomor `0` | Muncul "Habit tidak ditemukan" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan" | Muncul "Habit tidak ditemukan" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan" | Pass |
| TC-DEL-12 | FR-02, NFR-04 | Tolak nomor berupa teks | D1 | Menu `2` → Nomor `abc` → Nomor `0` | Muncul "Masukkan angka" dan prompt nomor diulang. App tidak crash. Setelah `0` muncul "Aksi dibatalkan" | Muncul "Masukkan angka" dan prompt nomor diulang. App tidak crash. Setelah `0` muncul "Aksi dibatalkan" | Pass|
| TC-DEL-13 | FR-02, NFR-04 | Tolak nomor kosong | D1 | Menu `2` → Nomor (langsung Enter) → Nomor `0` | Muncul "Masukkan angka" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan" | Muncul "Masukkan angka" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan" |Pass |
| TC-DEL-14 | FR-02, NFR-05 | Batalkan di prompt nomor habit | D1 | Menu `2` → Nomor `0` | Muncul "Aksi dibatalkan" dan kembali ke main menu. Tidak ada konfirmasi yang ditampilkan dan `data.json` tidak berubah | Muncul "Aksi dibatalkan" dan kembali ke main menu. Tidak ada konfirmasi yang ditampilkan dan `data.json` tidak berubah | Pass |

### UC3: Tandai Habit Selesai (FR-03)

| ID | Req | Deskripsi | Precondition | Input / langkah | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|---|
| TC-MRK-01 | FR-03, NFR-01 | Tandai habit boolean selesai (nomor pertama) | D1 | Menu `3` → Nomor `1` | Judul daftar "Habit boolean hari ini (tanggal hari ini)". Hanya habit boolean yang tampil: `1 Baca buku [ ] belum` dan `2 Olahraga [ ] belum`.<br>Setelah `1` muncul "Habit Baca buku ditandai selesai". `data.json` memuat log habit_id 2, date hari ini, value true | Judul daftar "Habit boolean hari ini (tanggal hari ini)". Hanya habit boolean yang tampil: `1 Baca buku [ ] belum` dan `2 Olahraga [ ] belum`.<br>Setelah `1` muncul "Habit Baca buku ditandai selesai". `data.json` memuat log habit_id 2, date hari ini, value true |Pass |
| TC-MRK-02 | FR-03 | Nomor mengikuti daftar boolean, bukan daftar seluruh habit (nomor terakhir) | D1 | Menu `3` → Nomor `2` | Muncul "Habit Olahraga ditandai selesai". Log tercatat untuk habit_id 3 (Olahraga), bukan habit_id 2 (Baca buku, yang berada di nomor 2 pada daftar seluruh habit) | Muncul "Habit Olahraga ditandai selesai". Log tercatat untuk habit_id 3 (Olahraga), bukan habit_id 2 (Baca buku, yang berada di nomor 2 pada daftar seluruh habit) |Pass |
| TC-MRK-03 | FR-03 | Status hari ini tampil pada daftar | D2 | Menu `3` → Nomor `0` | Daftar: `1 Baca buku [x] sudah` dan `2 Olahraga [ ] belum`. Setelah `0` muncul "Aksi dibatalkan" | Daftar: `1 Baca buku [x] sudah` dan `2 Olahraga [ ] belum`. Setelah `0` muncul "Aksi dibatalkan" | Pass|
| TC-MRK-04 | FR-03, NFR-04 | Tolak menandai habit yang sudah ditandai hari ini | D2 | Menu `3` → Nomor `1` | Muncul "Habit sudah ditandai hari ini" dan kembali ke main menu. Log Baca buku hari ini tetap satu (tidak ada log ganda) | Muncul "Habit sudah ditandai hari ini" dan kembali ke main menu. Log Baca buku hari ini tetap satu (tidak ada log ganda) | Pass |
| TC-MRK-05 | FR-03, NFR-04 | Tandai selesai saat tidak ada habit boolean | D4 | Menu `3` | Muncul "Belum ada habit boolean" dan kembali ke main menu | Muncul "Belum ada habit boolean" dan kembali ke main menu |Pass |
| TC-MRK-06 | FR-03, NFR-04 | Tandai selesai saat belum ada habit sama sekali | D0 | Menu `3` | Muncul "Belum ada habit boolean" dan kembali ke main menu | Menampilkan "Belum ada habit boolean" dan langsung kembali ke main menu saat Enter ditekan. | Pass |
| TC-MRK-07 | FR-03, NFR-04 | Tolak nomor di atas batas daftar boolean (jumlah habit boolean + 1) | D1 | Menu `3` → Nomor `3` → Nomor `0` | Muncul "Habit tidak ditemukan" dan prompt nomor diulang (walaupun total habit ada 4). Setelah `0` muncul "Aksi dibatalkan" | Nomor `3` ditolak dengan pesan "Habit tidak ditemukan" meskipun total habit ada 4, lalu prompt nomor diulang. Setelah input `0`, tampil "Aksi dibatalkan". | Pass |
| TC-MRK-08 | FR-03, NFR-04 | Tolak nomor negatif | D1 | Menu `3` → Nomor `-1` → Nomor `0` | Muncul "Habit tidak ditemukan" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan" | Nomor `-1` ditolak dengan pesan "Habit tidak ditemukan" dan prompt nomor diulang. Input `0` membatalkan aksi. | Pass |
| TC-MRK-09 | FR-03, NFR-04 | Tolak nomor berupa teks | D1 | Menu `3` → Nomor `abc` → Nomor `0` | Muncul "Masukkan angka" dan prompt nomor diulang. App tidak crash. Setelah `0` muncul "Aksi dibatalkan" | Input teks `abc` ditangani tanpa crash; tampil "Masukkan angka" dan prompt nomor diulang. Setelah `0`, muncul "Aksi dibatalkan". | Pass |
| TC-MRK-10 | FR-03, NFR-05 | Batalkan di prompt nomor habit | D1 | Menu `3` → Nomor `0` | Muncul "Aksi dibatalkan" dan kembali ke main menu. `data.json` tidak berubah (tidak ada log baru) | Langsung menampilkan "Aksi dibatalkan" dan kembali ke main menu; `logs` di `data.json` tetap kosong. | Pass |
| TC-MRK-11 | FR-03 | Penanda kemarin tidak dihitung sebagai hari ini | D5 | Menu `3` → Nomor `1` | Baca buku tampil `[ ] belum` (log kemarin tidak dihitung). Setelah `1` muncul "Habit Baca buku ditandai selesai". `data.json` memuat dua log terpisah untuk Baca buku: satu bertanggal kemarin dan satu bertanggal hari ini | Baca buku tampil dengan status `[ ] belum` karena log kemarin tidak dihitung. Setelah pilih `1`, muncul "Habit Baca buku ditandai selesai" dan `data.json` menyimpan 2 log terpisah (kemarin dan hari ini). | Pass |

### UC4: Tambah Progress Habit Numerik (FR-04)

| ID | Req | Deskripsi | Precondition | Input / langkah | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|---|
| TC-PRG-01 | FR-04, NFR-01 | Tambah progress habit numerik yang valid | D1 | Menu `4` → Nomor `1` → Nilai `3` | Judul daftar "Habit numerik hari ini (tanggal hari ini)". Hanya habit numerik yang tampil: `1 Minum air 0/8` dan `2 Baca halaman 0/20`.<br>Setelah nilai `3` muncul "Progress Minum air: 3/8". `data.json` memuat log habit_id 1, date hari ini, value 3 | Tampil judul "Habit numerik hari ini" beserta tanggal hari ini dan daftar `1 Minum air 0/8` serta `2 Baca halaman 0/20`. Setelah nilai `3`, muncul "Progress Minum air: 3/8" dan `data.json` mencatat log `habit_id`: 1 bernilai 3. | Pass |
| TC-PRG-02 | FR-04 | Progress baru ditambahkan ke progress hari ini yang sudah ada | D2 | Menu `4` → Nomor `1` → Nilai `2` | Daftar menampilkan `Minum air 5/8`. Setelah nilai `2` muncul "Progress Minum air: 7/8". Log Minum air hari ini tetap satu dengan value 7 | Daftar menampilkan `Minum air 5/8`. Setelah nilai `2`, tampil "Progress Minum air: 7/8" dan log hari ini di `data.json` tetap satu entri dengan `value`: 7. | Pass |
| TC-PRG-03 | FR-04 | Progress tepat mencapai target | D2 | Menu `4` → Nomor `1` → Nilai `3` | Muncul "Progress Minum air: 8/8" tanpa pesan error. Value 8 tersimpan | Menampilkan "Progress Minum air: 8/8" tanpa pesan error, dan `value`: 8 tersimpan di `data.json`. | Pass |
| TC-PRG-04 | FR-04 | Progress melebihi target bukan error | D2 | Menu `4` → Nomor `1` → Nilai `5` | Muncul "Progress Minum air: 10/8" tanpa pesan error. Value 10 tersimpan apa adanya | Menampilkan "Progress Minum air: 10/8" tanpa pesan error, dan `value`: 10 tersimpan apa adanya di `data.json`. | Pass |
| TC-PRG-05 | FR-04 | Batas bawah nilai progress yang valid (1) | D1 | Menu `4` → Nomor `1` → Nilai `1` | Muncul "Progress Minum air: 1/8". Value 1 tersimpan | Menampilkan "Progress Minum air: 1/8" dan menyimpan `value`: 1 di `data.json`. | Pass |
| TC-PRG-06 | FR-04 | Nomor mengikuti daftar numerik, bukan daftar seluruh habit | D1 | Menu `4` → Nomor `2` → Nilai `4` | Muncul "Progress Baca halaman: 4/20". Log tercatat untuk habit_id 4 (Baca halaman). Progress Minum air tidak berubah | Setelah pilih nomor `2` dan nilai `4`, tampil "Progress Baca halaman: 4/20"; `data.json` mencatat log untuk `habit_id`: 4 dan Minum air tetap kosong. | Pass |
| TC-PRG-07 | FR-04, NFR-04 | Tolak nilai progress negatif | D1 | Menu `4` → Nomor `1` → Nilai `-3` → Nilai `0` | Muncul "Masukkan angka lebih dari 0" dan prompt nilai diulang. Setelah `0` muncul "Aksi dibatalkan". `data.json` tidak berubah | Nilai `-3` ditolak dengan pesan "Masukkan angka lebih dari 0" dan prompt nilai diulang. Setelah input `0`, tampil "Aksi dibatalkan" dan `data.json` tidak berubah. | Pass |
| TC-PRG-08 | FR-04, NFR-04 | Tolak nilai progress berupa teks | D1 | Menu `4` → Nomor `1` → Nilai `abc` → Nilai `0` | Muncul "Masukkan angka lebih dari 0" dan prompt nilai diulang. App tidak crash. Setelah `0` muncul "Aksi dibatalkan" | Input teks `abc` tidak membuat app crash; tampil "Masukkan angka lebih dari 0" dan prompt diulang. Input `0` membatalkan aksi. | Pass |
| TC-PRG-09 | FR-04, NFR-04 | Tolak nilai progress desimal | D1 | Menu `4` → Nomor `1` → Nilai `2.5` → Nilai `0` | Muncul "Masukkan angka lebih dari 0" dan prompt nilai diulang. Setelah `0` muncul "Aksi dibatalkan" | Nilai desimal `2.5` ditolak dengan pesan "Masukkan angka lebih dari 0" dan prompt diulang. Setelah `0`, tampil "Aksi dibatalkan". | Pass |
| TC-PRG-10 | FR-04, NFR-04 | Tolak nilai progress kosong | D1 | Menu `4` → Nomor `1` → Nilai (langsung Enter) → Nilai `0` | Muncul "Masukkan angka lebih dari 0" dan prompt nilai diulang. Setelah `0` muncul "Aksi dibatalkan" | Enter kosong pada prompt nilai ditolak dengan pesan "Masukkan angka lebih dari 0" dan prompt diulang. Input `0` membatalkan aksi. | Pass |
| TC-PRG-11 | FR-04, NFR-04 | Tambah progress saat tidak ada habit numerik | D3 | Menu `4` | Muncul "Belum ada habit numerik" dan kembali ke main menu | Menampilkan "Belum ada habit numerik" dan langsung kembali ke main menu. | Pass |
| TC-PRG-12 | FR-04, NFR-04 | Tambah progress saat belum ada habit sama sekali | D0 | Menu `4` | Muncul "Belum ada habit numerik" dan kembali ke main menu | Menampilkan "Belum ada habit numerik" dan langsung kembali ke main menu. | Pass |
| TC-PRG-13 | FR-04, NFR-04 | Tolak nomor di atas batas daftar numerik (jumlah habit numerik + 1) | D1 | Menu `4` → Nomor `3` → Nomor `0` | Muncul "Habit tidak ditemukan" dan prompt nomor diulang (walaupun total habit ada 4). Setelah `0` muncul "Aksi dibatalkan" | Nomor `3` ditolak dengan pesan "Habit tidak ditemukan" meskipun total habit 4, lalu prompt diulang. Input `0` membatalkan aksi. | Pass |
| TC-PRG-14 | FR-04, NFR-04 | Tolak nomor negatif | D1 | Menu `4` → Nomor `-1` → Nomor `0` | Muncul "Habit tidak ditemukan" dan prompt nomor diulang. Setelah `0` muncul "Aksi dibatalkan" | Nomor `-1` ditolak dengan pesan "Habit tidak ditemukan" dan prompt diulang. Input `0` menampilkan "Aksi dibatalkan". | Pass |
| TC-PRG-15 | FR-04, NFR-04 | Tolak nomor berupa teks | D1 | Menu `4` → Nomor `abc` → Nomor `0` | Muncul "Masukkan angka" dan prompt nomor diulang. App tidak crash. Setelah `0` muncul "Aksi dibatalkan" | Input `abc` tidak menyebabkan crash; tampil "Masukkan angka" dan prompt nomor diulang. Setelah `0`, tampil "Aksi dibatalkan". | Pass |
| TC-PRG-16 | FR-04, NFR-05 | Batalkan di prompt nomor habit | D1 | Menu `4` → Nomor `0` | Muncul "Aksi dibatalkan" dan kembali ke main menu. Prompt nilai tidak muncul dan `data.json` tidak berubah | Menampilkan "Aksi dibatalkan" dan kembali ke main menu tanpa prompt nilai; `data.json` tidak berubah. | Pass |
| TC-PRG-17 | FR-04, NFR-05 | Batalkan di prompt nilai progress | D2 | Menu `4` → Nomor `1` → Nilai `0` | Muncul "Aksi dibatalkan" dan kembali ke main menu. Progress Minum air tetap 5 dan `data.json` tidak berubah | Input `0` pada prompt nilai menampilkan "Aksi dibatalkan" dan kembali ke main menu; progress Minum air di `data.json` tetap 5. | Pass |
| TC-PRG-18 | FR-04 | Progress kemarin tidak dihitung sebagai progress hari ini | D5 | Menu `4` → Nomor `1` → Nilai `2` | Daftar menampilkan `Minum air 0/8`. Setelah nilai `2` muncul "Progress Minum air: 2/8". Log kemarin (value 5) tetap ada dan log baru hari ini bernilai 2 | Daftar menampilkan `Minum air 0/8`. Setelah nilai `2`, tampil "Progress Minum air: 2/8"; `data.json` menyimpan log baru hari ini bernilai 2 tanpa mengubah log kemarin (5). | Pass |

### UC5: Lihat Statistik Hari Ini (FR-05)

| ID | Req | Deskripsi | Precondition | Input / langkah | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|---|
| TC-STA-01 | FR-05 | Statistik saat belum ada habit | D0 | Menu `5` | Muncul "Belum ada habit" dan kembali ke main menu | Menampilkan "Belum ada habit" dan kembali ke main menu. | Pass |
| TC-STA-02 | FR-05, NFR-03 | Statistik campuran boolean dan numerik | D2 | Menu `5` | Judul "Statistik hari ini (tanggal hari ini)". Baris: `Minum air 5/8`, `Baca buku Selesai`, `Olahraga Belum`, `Baca halaman 20/20`. Ringkasan "Habit tercapai: 2 dari 4" | Tampil judul "Statistik hari ini" dengan tanggal hari ini, baris `Minum air 5/8`, `Baca buku Selesai`, `Olahraga Belum`, `Baca halaman 20/20`, serta ringkasan "Habit tercapai: 2 dari 4". | Pass |
| TC-STA-03 | FR-05 | Statistik saat belum ada aktivitas hari ini | D1 | Menu `5` | Baris: `Minum air 0/8`, `Baca buku Belum`, `Olahraga Belum`, `Baca halaman 0/20`. Ringkasan "Habit tercapai: 0 dari 4" | Semua habit tampil 0/Belum (`Minum air 0/8`, `Baca buku Belum`, `Olahraga Belum`, `Baca halaman 0/20`) dengan ringkasan "Habit tercapai: 0 dari 4". | Pass |
| TC-STA-04 | FR-05 | Progress satu di bawah target belum dihitung tercapai | D1 + log hari ini: Minum air 7, Baca halaman 19 | Menu `5` | Baris: `Minum air 7/8`, `Baca buku Belum`, `Olahraga Belum`, `Baca halaman 19/20`. Ringkasan "Habit tercapai: 0 dari 4" | Menampilkan `Minum air 7/8`, `Baca buku Belum`, `Olahraga Belum`, `Baca halaman 19/20` dengan ringkasan "Habit tercapai: 0 dari 4". | Pass |
| TC-STA-05 | FR-05 | Progress melebihi target tetap dihitung tercapai dan ditampilkan apa adanya | D1 + log hari ini: Minum air 10 | Menu `5` | Baris Minum air tampil `10/8`. Ringkasan "Habit tercapai: 1 dari 4" | Baris Minum air tampil `10/8` dan terhitung tercapai pada ringkasan "Habit tercapai: 1 dari 4". | Pass |
| TC-STA-06 | FR-05 | Semua habit tercapai | D3 + log hari ini: Baca buku true, Olahraga true | Menu `5` | Baris: `Baca buku Selesai` dan `Olahraga Selesai`. Ringkasan "Habit tercapai: 2 dari 2" | Menampilkan `Baca buku Selesai` dan `Olahraga Selesai` dengan ringkasan "Habit tercapai: 2 dari 2". | Pass |
| TC-STA-07 | FR-05 | Catatan tanggal lain tidak ikut dihitung | D5 | Menu `5` | Semua habit tampil sebagai belum: `Minum air 0/8`, `Baca buku Belum`, `Olahraga Belum`, `Baca halaman 0/20`. Ringkasan "Habit tercapai: 0 dari 4" | Log kemarin diabaikan sehingga semua habit tampil 0/Belum dan ringkasan "Habit tercapai: 0 dari 4". | Pass |
| TC-STA-08 | FR-05, NFR-01 | Melihat statistik tidak mengubah data | D2 | Salin `data.json` (atau catat checksum-nya), pilih menu `5`, lalu bandingkan setelah selesai | Isi `data.json` sebelum dan sesudah identik | Isi file `data.json` sebelum dan sesudah menjalankan menu `5` identik (byte-for-byte sama). | Pass |
| TC-STA-09 | FR-05 | Tanggal "hari ini" ditentukan ulang setiap aksi, bukan hanya saat app dibuka | D2 | Jalankan app. Tanpa menutup app, ubah tanggal sistem menjadi 1 hari setelahnya. Pilih menu `5` | Judul statistik memakai tanggal sistem yang baru. Baris: `Minum air 0/8`, `Baca buku Belum`, `Olahraga Belum`, `Baca halaman 0/20`. Ringkasan "Habit tercapai: 0 dari 4". (Kembalikan tanggal sistem setelah test) | Judul statistik mengikuti tanggal sistem yang baru diubah, semua habit tampil 0/Belum dengan ringkasan "Habit tercapai: 0 dari 4". | Pass |

### Menu Utama (NFR-03, NFR-04, NFR-05)

| ID | Req | Deskripsi | Precondition | Input / langkah | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|---|
| TC-MNU-01 | NFR-03 | Tampilan main menu | D0 | Jalankan `python src/main.py` | Tampil header (garis `=`, teks "HabitCLI" di tengah dengan `-`, garis `=`) lalu daftar: 1 Tambah habit, 2 Hapus habit, 3 Tandai habit selesai, 4 Tambah progress habit, 5 Lihat statistik hari ini, 0 Keluar, dan prompt "Pilih menu: " | Header `HabitCLI` tampil diapit garis `=` dan `-`, diikuti daftar menu `1` sampai `5` dan `0. Keluar`, serta prompt `Pilih menu: `. | Pass |
| TC-MNU-02 | NFR-03, NFR-04 | Tolak pilihan menu di atas batas (6) | D0 | Menu `6` → Menu `0` | Muncul "Pilihan tidak valid" dan prompt menu diulang. Setelah `0` app keluar | Pilihan `6` ditolak dengan pesan "Pilihan tidak valid" dan prompt menu diulang; setelah `0`, aplikasi keluar. | Pass |
| TC-MNU-03 | NFR-04 | Tolak pilihan menu negatif | D0 | Menu `-1` → Menu `0` | Muncul "Pilihan tidak valid" dan prompt menu diulang. Setelah `0` app keluar | Pilihan `-1` ditolak dengan pesan "Pilihan tidak valid" dan prompt menu diulang; setelah `0`, aplikasi keluar. | Pass |
| TC-MNU-04 | NFR-04 | Tolak pilihan menu berupa teks | D0 | Menu `abc` → Menu `0` | Muncul "Pilihan tidak valid" dan prompt menu diulang. App tidak crash | Input `abc` tidak membuat app crash; tampil "Pilihan tidak valid" dan prompt menu diulang. | Pass |
| TC-MNU-05 | NFR-04 | Tolak pilihan menu kosong | D0 | Menu (langsung Enter) → Menu `0` | Muncul "Pilihan tidak valid" dan prompt menu diulang. App tidak crash | Enter kosong ditolak dengan pesan "Pilihan tidak valid" tanpa crash, lalu prompt menu diulang. | Pass |
| TC-MNU-06 | NFR-03, NFR-05 | Pilihan 0 di main menu berarti Keluar, bukan batal | D0 | Menu `0` | Muncul "Data tersimpan. Sampai jumpa!" dan app berhenti (kembali ke shell). Tidak muncul "Aksi dibatalkan" | Menampilkan "Data tersimpan. Sampai jumpa!" dan langsung keluar ke shell tanpa pesan "Aksi dibatalkan". | Pass |
| TC-MNU-07 | NFR-03 | Setelah aksi selesai, app menunggu Enter lalu kembali ke main menu | D2 | Menu `5`, lihat hasil, lalu tekan Enter | Setelah statistik tampil, app menunggu Enter. Main menu baru tampil kembali setelah Enter ditekan | Setelah statistik tampil, aplikasi menunggu Enter sebelum menampilkan kembali main menu. | Pass |
| TC-MNU-08 | NFR-02 | Tekan Ctrl+C di main menu | D0 | Jalankan app, tekan Ctrl+C pada prompt "Pilih menu: " | App berhenti dengan pesan penutup, tanpa traceback Python | Saat ditekan Ctrl+C di prompt menu, aplikasi berhenti rapi dengan pesan "Data tersimpan. Sampai jumpa!" tanpa traceback Python. | Pass |
| TC-MNU-09 | NFR-02 | Input ditutup (EOF) di main menu | D0 | Jalankan app, tekan Ctrl+D (Linux/macOS) atau Ctrl+Z lalu Enter (Windows) pada prompt "Pilih menu: " | App berhenti dengan pesan penutup, tanpa traceback Python | Saat EOF diberikan pada prompt menu, aplikasi berhenti rapi dengan pesan penutup tanpa traceback. | Pass |
| TC-MNU-10 | NFR-05 | Ctrl+C di tengah aksi tidak meninggalkan data setengah jadi | D0 | Menu `1` → Nama `Baca buku` → tekan Ctrl+C pada prompt tipe. Jalankan app lagi, pilih menu `5` | App berhenti dengan pesan penutup tanpa traceback. Habit "Baca buku" tidak tersimpan: setelah dijalankan ulang menu `5` menampilkan "Belum ada habit" | Saat ditekan Ctrl+C di prompt tipe, aplikasi berhenti tanpa traceback (muncul pesan penutup) dan saat dibuka ulang menu `5` menampilkan "Belum ada habit" ("Baca buku" tidak tersimpan). | Pass |

### Penyimpanan Data (NFR-01, NFR-02)

Test di bagian ini memanipulasi `data.json` secara langsung. Hapus `data.json.bak` sebelum setiap test yang memeriksanya.

| ID | Req | Deskripsi | Precondition | Input / langkah | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|---|
| TC-STO-01 | NFR-01, NFR-02 | `data.json` belum ada | D0 | Jalankan app. Tambah habit boolean `Baca buku` lewat menu `1`, lalu menu `0` | App berjalan tanpa peringatan maupun error saat start. Setelah habit ditambahkan, `data.json` ada dan berisi `last_id` 1 dan 1 habit | Aplikasi berjalan tanpa peringatan; setelah menambah "Baca buku", `data.json` dibuat dengan `last_id`: 1 dan 1 habit. | Pass |
| TC-STO-02 | NFR-02 | `data.json` kosong (0 byte) | File `data.json` kosong | Jalankan app, pilih menu `5` | Tanpa peringatan dan tanpa crash. Menu `5` menampilkan "Belum ada habit" | File kosong (0 byte) ditangani tanpa peringatan maupun crash; menu `5` menampilkan "Belum ada habit". | Pass |
| TC-STO-03 | NFR-02 | `data.json` bukan JSON yang valid | File `data.json` berisi teks `{"habits": [` (JSON terpotong) | Jalankan app, pilih menu `5` | Muncul peringatan "Peringatan: data.json tidak dapat dibaca, file lama disimpan sebagai data.json.bak". App tidak crash dan menu tampil.<br>`data.json.bak` ada dan isinya sama dengan file lama. Menu `5` menampilkan "Belum ada habit" | Tampil peringatan "Peringatan: data.json tidak dapat dibaca, file lama disimpan sebagai data.json.bak", `data.json.bak` berisi JSON rusak lama, dan menu `5` menampilkan "Belum ada habit". | Pass |
| TC-STO-04 | NFR-02 | JSON valid tetapi struktur tidak lengkap | File `data.json` berisi `{"habits": []}` (tanpa `logs` dan `last_id`) | Jalankan app, pilih menu `5` | Muncul peringatan yang sama seperti TC-STO-03. `data.json.bak` dibuat. App berjalan dengan data kosong | Tampil peringatan yang sama seperti TC-STO-03, `data.json.bak` terbentuk, dan aplikasi berjalan normal dengan data kosong. | Pass |
| TC-STO-05 | NFR-02 | Tipe field salah | File `data.json` berisi `{"last_id": 0, "habits": "abc", "logs": []}` | Jalankan app, pilih menu `5` | Muncul peringatan yang sama seperti TC-STO-03. `data.json.bak` dibuat. App tidak crash dan berjalan dengan data kosong | Tampil peringatan yang sama, `data.json.bak` terbentuk, dan aplikasi berjalan tanpa crash dengan data kosong. | Pass |
| TC-STO-06 | NFR-02 | Tipe habit tidak dikenal | File `data.json` berisi `{"last_id": 1, "habits": [{"id": 1, "name": "Lari", "type": "weekly"}], "logs": []}` | Jalankan app, pilih menu `5` | Muncul peringatan yang sama seperti TC-STO-03. `data.json.bak` dibuat. App berjalan dengan data kosong | Tampil peringatan yang sama, `data.json.bak` terbentuk, dan aplikasi berjalan normal dengan data kosong. | Pass |
| TC-STO-07 | NFR-02 | Habit numerik tanpa target | File `data.json` berisi `{"last_id": 1, "habits": [{"id": 1, "name": "Minum air", "type": "numeric"}], "logs": []}` | Jalankan app, pilih menu `5` | Muncul peringatan yang sama seperti TC-STO-03. `data.json.bak` dibuat. App berjalan dengan data kosong | Tampil peringatan yang sama, `data.json.bak` terbentuk, dan aplikasi berjalan normal dengan data kosong. | Pass |
| TC-STO-08 | NFR-02 | Menambah habit pertama setelah file rusak tidak menimpa cadangan | Hasil TC-STO-03 (`data.json.bak` sudah ada) | Menu `1` → Nama `Baca buku` → Tipe `1`, lalu menu `0` | `data.json` yang baru berisi 1 habit (Baca buku). `data.json.bak` tetap berisi isi rusak yang lama (tidak tertimpa) | Setelah menambah "Baca buku", `data.json` baru menyimpan 1 habit tersebut dan `data.json.bak` tetap mempertahankan isi file rusak yang lama. | Pass |
| TC-STO-09 | NFR-01 | Data tetap ada setelah app ditutup dan dijalankan lagi | D0 | Menu `1` → Nama `Minum air` → Tipe `2` → Target `8`. Menu `4` → Nomor `1` → Nilai `3`. Menu `0`. Jalankan app lagi, pilih menu `5` | Setelah dijalankan ulang, statistik menampilkan `Minum air 3/8` dan "Habit tercapai: 0 dari 1" | Setelah ditutup dan dibuka kembali, menu `5` tetap menampilkan `Minum air 3/8` dan "Habit tercapai: 0 dari 1". | Pass |
| TC-STO-10 | NFR-01 | Data disimpan setiap ada perubahan, tanpa harus memilih Keluar | D0 | Menu `1` → Nama `Baca buku` → Tipe `1`. Tutup paksa app (Ctrl+C atau tutup terminal) tanpa memilih Keluar. Jalankan app lagi, pilih menu `5` | Habit "Baca buku" masih ada: `Baca buku Belum` dan "Habit tercapai: 0 dari 1" | Setelah habit "Baca buku" ditambahkan dan aplikasi ditutup paksa tanpa memilih Keluar, saat dijalankan ulang menu `5` tetap menampilkan `Baca buku Belum` dan "Habit tercapai: 0 dari 1". | Pass |
| TC-STO-11 | NFR-01 | `data.json` selalu di folder utama proyek, di mana pun app dijalankan | D1 | Pindah ke folder lain (misalnya `cd ..`), jalankan app dengan path ke `src/main.py` proyek, lalu pilih menu `5` | Keempat habit pada D1 terbaca (data.json folder proyek yang dipakai). Tidak ada `data.json` baru di folder tempat perintah dijalankan | Saat dijalankan dari folder induk, keempat habit D1 tetap terbaca dari `data.json` proyek dan tidak ada `data.json` baru di folder induk. | Pass |
| TC-STO-12 | NFR-01, NFR-02 | Gagal menyimpan data | D1, lalu buat folder proyek tidak dapat ditulis (Linux/macOS: `chmod a-w <folder proyek>` bukan sebagai root. Windows: set `data.json` menjadi Read-only) | Jalankan app. Menu `1` → Nama `Jurnal` → Tipe `1`, lalu pilih menu `5` | Muncul "Gagal menyimpan data: <alasan dari sistem>". App tidak crash dan kembali ke main menu. Menu `5` pada sesi yang sama masih menampilkan Jurnal. `data.json` tidak berubah. Setelah izin dikembalikan dan app dijalankan ulang, Jurnal tidak ada | Saat `data.json` read-only, tampil "Gagal menyimpan data: ..." tanpa crash dan kembali ke main menu; di sesi yang sama "Jurnal" tampil di menu `5`, namun setelah dijalankan ulang "Jurnal" tidak ada dan `data.json` tidak berubah. | Pass |

## Test Cases (Run 2, setelah perbaikan)

Isi hanya untuk test yang `Fail` pada Run 1, setelah bug diperbaiki dan test dijalankan ulang.

| ID | Actual result | Result |
|---|---|---|
| | | |

## Keterlacakan Requirement

| Requirement | Test case |
|---|---|
| FR-01 Tambah habit | TC-ADD-01 sampai TC-ADD-20 |
| FR-02 Hapus habit | TC-DEL-01 sampai TC-DEL-14 |
| FR-03 Tandai habit boolean selesai | TC-MRK-01 sampai TC-MRK-11 |
| FR-04 Tambah progress habit numerik | TC-PRG-01 sampai TC-PRG-18 |
| FR-05 Lihat statistik hari ini | TC-STA-01 sampai TC-STA-09 |
| NFR-01 Data disimpan di `data.json` | TC-ADD-01, TC-ADD-02, TC-DEL-01, TC-MRK-01, TC-PRG-01, TC-STA-08, TC-STO-01, TC-STO-09 sampai TC-STO-12 |
| NFR-02 `data.json` rusak tidak membuat app crash | TC-STO-01 sampai TC-STO-08, TC-STO-12, TC-MNU-08, TC-MNU-09 |
| NFR-03 Semua fitur lewat menu bernomor | TC-MNU-01, TC-MNU-02, TC-MNU-06, TC-MNU-07, TC-STA-02 |
| NFR-04 Input tidak valid ditolak dengan pesan jelas | TC-ADD-05 sampai TC-ADD-15, TC-DEL-08 sampai TC-DEL-13, TC-MRK-04 sampai TC-MRK-09, TC-PRG-07 sampai TC-PRG-15, TC-MNU-02 sampai TC-MNU-05 |
| NFR-05 Batalkan aksi tanpa mengubah data | TC-ADD-18 sampai TC-ADD-20, TC-DEL-07, TC-DEL-14, TC-MRK-10, TC-PRG-16, TC-PRG-17, TC-MNU-06, TC-MNU-10 |

## Summary

Total 94 test case.

- Run 1: 94 pass, 0 fail.
- Run 2 (setelah perbaikan): ___ dari ___ test yang gagal sekarang pass.

Catatan penguji:
1. Pesan penutup saat `Ctrl+C` perlu diganti karena tetap menampilkan "Data tersimpan. Sampai jumpa!", padahal pada skenario pembatalan di tengah aksi (seperti `TC-MNU-10`) data "Baca buku" tidak tersimpan.
2. Perlu ada handling khusus untuk input bilangan desimal pada target habit numerik (dan progress numerik), karena saat ini pesan error yang muncul adalah "Masukkan angka lebih dari 0" (atau "target harus lebih dari 0"), yang kurang menjelaskan bahwa input harus berupa bilangan bulat.
