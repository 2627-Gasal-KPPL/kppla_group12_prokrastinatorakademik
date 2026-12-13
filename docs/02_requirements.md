# Requirements
Bagian ini berisi kebutuhan fungsional dan non-fungsional HabitCLI. Aplikasi mendukung dua tipe habit:
- **Boolean**: habit dicatat sebagai sudah atau belum dilakukan pada hari itu.
- **Numerik**: habit yang diukur dengan angka terhadap target harian yang ditetapkan user.

## Functional Requirements
| ID | Kebutuhan |
|----|-----------|
|FR-01|User dapat menambah habit baru dengan nama dan tipe (boolean atau numerik). Habit bertipe numerik memiliki target harian|
|FR-02|User dapat menghapus habit|
|FR-03|User dapat menandai habit bertipe boolean sebagai sudah dilakukan hari ini|
|FR-04|User dapat menambah progress habit numerik hari ini, termasuk melebihi target|
|FR-05|User dapat melihat statistik hari ini|

Catatan: "hari ini" adalah tanggal pada jam sistem lokal, dan ditentukan ulang setiap kali user menjalankan aksi (bukan hanya saat app dibuka).

## Non-Functional Requirements
|ID|Kebutuhan|
|--|--|
|NFR-01|Data disimpan di `data.json`|
|NFR-02|Jika `data.json` rusak, aplikasi tidak crash|
|NFR-03|Semua fitur diakses lewat menu bernomor di terminal|
|NFR-04|Input tidak valid ditolak dengan pesan yang jelas|
|NFR-05|User dapat membatalkan aksi yang sedang berjalan dan kembali ke main menu tanpa mengubah data|