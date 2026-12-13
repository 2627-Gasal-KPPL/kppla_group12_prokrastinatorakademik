# HabitCLI

HabitCLI adalah aplikasi habit tracker berbasis command line yang ditulis dengan Python. Pengguna dapat menambah dan menghapus kebiasaan, menandai kebiasaan yang sudah dilakukan, menambah progress kebiasaan yang diukur dengan angka (misalnya jumlah gelas air), dan melihat statistik hari ini langsung dari terminal. Semua data tersimpan di `data.json`, sehingga aplikasi berjalan tanpa akun maupun internet.

## Identitas Kelompok

| | |
|---|---|
| Kelompok | 12 (Prokrastinator Akademik) |
| Mata kuliah | Konsep Pengembangan Perangkat Lunak (KPPL) |
| Program studi | Teknik Informatika |

| Nama | NRP |
|---|---|
| Tri Zuyyina Rohmah | 5025251043 |
| Husna 'Akifah | 5025251049 |

## Petunjuk Penggunaan

### Prasyarat
- Python 3.8 atau lebih baru
- Tidak ada library tambahan, hanya modul bawaan Python

### Menjalankan aplikasi
```bash
git clone https://github.com/2627-Gasal-KPPL/kppla_group12_prokrastinatorakademik.git
cd kppla_group12_prokrastinatorakademik
python src/main.py
```
Di beberapa sistem perintahnya `python3 src/main.py`. Aplikasi bisa dijalankan dari folder mana pun karena `data.json` selalu dibuat di folder utama proyek.

### Cara memakai
1. Setelah aplikasi berjalan, main menu tampil. Ketik nomor menu lalu tekan Enter.
2. Ikuti pertanyaan yang muncul, misalnya nama habit atau nomor habit pada daftar.
3. Setelah aksi selesai, tekan Enter untuk kembali ke main menu.
4. Pilih `0` di main menu untuk keluar.

Contoh menambah habit numerik:
```
Pilih menu: 1
Nama (0 untuk batal)                       : Minum air
Tipe target (1 Boolean, 2 Numerik, 0 batal): 2
Target harian (0 untuk batal)  : 8
Habit Minum air berhasil ditambahkan
```

### Hal yang perlu diketahui
- **Tipe habit:** *Boolean* dicatat sudah atau belum dilakukan hari ini. *Numerik* diukur dengan angka terhadap target harian, dan progress boleh melebihi target.
- **Membatalkan aksi:** pada prompt isian apa pun, ketik `0` untuk membatalkan dan kembali ke main menu tanpa mengubah data. Pada konfirmasi hapus, jawab `n`.
- **Nomor habit:** nomor yang diketik adalah nomor urut pada daftar yang sedang tampil, bukan id.
- **Hari ini:** mengikuti tanggal pada jam sistem komputer.
- **Input tidak valid** ditolak dengan pesan yang jelas dan kamu diminta mengisi ulang.
- **`data.json` rusak:** aplikasi tidak crash. File lama disimpan sebagai `data.json.bak`, lalu aplikasi berjalan dengan data kosong.

## Commands

### Perintah terminal

| Perintah | Fungsi |
|---|---|
| `python src/main.py` | Menjalankan HabitCLI |
| `git clone https://github.com/2627-Gasal-KPPL/kppla_group12_prokrastinatorakademik.git` | Mengambil proyek dari repository |

### Menu aplikasi

| Menu | Fungsi | Use case |
|---|---|---|
| `1` Tambah habit | Menambah habit baru dengan nama dan tipe (boolean atau numerik) | UC1 |
| `2` Hapus habit | Menghapus habit beserta seluruh catatannya, dengan konfirmasi y/n | UC2 |
| `3` Tandai habit selesai | Menandai habit boolean sudah dilakukan hari ini | UC3 |
| `4` Tambah progress habit | Menambah progress habit numerik hari ini | UC4 |
| `5` Lihat statistik hari ini | Menampilkan status semua habit dan jumlah yang tercapai | UC5 |
| `0` Keluar | Menutup aplikasi | - |

## Dokumen

| Dokumen | Isi |
|---|---|
| [`docs/01_plan.md`](docs/01_plan.md) | Rencana proyek: ringkasan, latar belakang, metode, pembagian tugas, jadwal |
| [`docs/02_requirements.md`](docs/02_requirements.md) | Kebutuhan fungsional dan non-fungsional |
| [`docs/03_use_case/use_cases.md`](docs/03_use_case/use_cases.md) | Use case dan diagram use case |
| [`docs/04_design.md`](docs/04_design.md) | Rancangan data, tampilan terminal, modul, dan arsitektur |
| [`docs/05_testing.md`](docs/05_testing.md) | Rencana dan hasil pengujian |