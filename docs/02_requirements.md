# Requirements

## Functional Requirements
| ID | Kebutuhan |
|----|-----------|
|FR-01| User dapat menambah habit baru dengan nama dan tipe (boolean atau numerik)|
|FR-02|User dapat menghapus habit|
|FR-03|User dapat menandai habit bertipe boolean sebagai sudah dilakukan|
|FR-04|User dapat menambah progress habit numerik hari ini|
|FR-05|User dapat melihat statistik harian|

## Non-Functional Requirements
|ID|Kebutuhan|
|--|--|
|NFR-01|Data disimpan di `data.json`|
|NFR-02|Jika `data.json` rusak, aplikasi tidak crash|
|NFR-03|Semua fitur diakses lewat menu bernomor di terminal, dan input tidak valid ditolak|