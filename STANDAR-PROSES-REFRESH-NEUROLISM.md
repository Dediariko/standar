# Standar Proses Refresh Neurolism — Pipeline Paralel

Ditetapkan pemilik 2026-12-24: "bangun sistem agar efektif dan cepat, bukan berputar tidak jelas."
Berlaku untuk semua gelombang refresh Neurolism. Standar isi tetap
`STANDAR-GAYA-PENULISAN-NEUROLISM.md` v1.8; dokumen ini mengatur **cara kerja**, bukan isi.

## Prinsip

1. **Pipeline, bukan antrean.** Penulis batch berikutnya jalan bersamaan pemeriksa batch
   sebelumnya. Tidak ada tahap yang menunggu batch lain selesai kecuali tab SI yang sama
   (publish/fetch/QC live memakai satu sesi si8, jadi ketiganya bergiliran, bukan paralel).
2. **Gerbang mesin dulu, manusia kemudian.** Sebelum publish dan sebelum pemeriksa manusia,
   `gerbang-mesin.py` wajib exit 0. Yang bisa dihitung mesin tidak boleh menghabiskan
   waktu pemeriksa: kata lama vs baru, judul, meta Anda, paragraf >30, Anda>1, H2→H3,
   frasa terlarang, frasa cetakan lama, ritme band (8–14, 26–30, dua-kalimat, pemukul,
   aforisme penutup), saya/Anda hadir, FK bukan anchor keluar (6b), penguat eksternal,
   gambar <140 KB, dan **kalimat ≥6 kata sama persis antarartikel** (cetakan otomatis).
3. **Cetakan dicek sebelum publish, bukan sesudah.** Daftar frasa cetakan di gerbang mesin
   ditambah setiap kali pemeriksa memvonis cetakan baru. Artikel yang gagal gerbang mesin
   diperbaiki di konten, tidak dipublish dulu baru ketahuan.
4. **Satu artikel gagal tidak menahan batch lain.** Artikel gagal masuk jalur perbaikan
   sendiri (fixer → gerbang mesin → publish ulang → QC ulang artikel itu saja). Batch
   berikutnya tetap jalan; laporan batch menyebut artikel yang masih di jalur perbaikan
   apa adanya, tidak menunggu semuanya bersih untuk bergerak.
5. **Laporan per batch begitu lulus.** Setiap batch yang lulus QC pemeriksa terpisah
   langsung dilaporkan (URL, judul, kata lama→baru, tanggal, vonis) tanpa menunggu
   gelombang selesai. Laporan akhir gelombang hanya merangkum.
6. **Pemeriksa bukan penulis** tetap berlaku; gerbang mesin tidak menggantikan vonis
   suara/cetakan manusia, ia menyaring yang terukur supaya pemeriksa fokus ke suara.
7. **Kecepatan dicatat per batch**: jam mulai menulis, gerbang mesin, publish, QC, dan
   jumlah putaran perbaikan, di `bukti/kecepatan.log` tiap gelombang. Sistem dinilai dari
   angka itu, bukan perasaan.

## Alur per batch (5 artikel)

```
fetch backup (SI, giliran)
  └─ 5 penulis paralel (konten saja) ──────────────┐
gerbang mesin per artikel (exit 0 wajib)            │ batch berikutnya
  └─ gagal → fixer paralel → gerbang lagi           │ menulis bersamaan
publish berurutan (SI, giliran)                     │
  └─ pemeriksa terpisah QC live (SI, giliran) ──────┘
       ├─ lulus → laporan batch saat itu juga
       └─ gagal per artikel → jalur perbaikan artikel itu saja, batch lain lanjut
```

## Aturan anti-berputar

- Perbaikan hanya menyentuh poin yang divonis gagal; isi yang sudah lulus tidak ditulis ulang.
- Putaran perbaikan kedua untuk artikel yang sama wajib menyebut kenapa putaran pertama
  belum menutup vonisnya.
- Peringatan cetakan pemeriksa langsung masuk daftar gerbang mesin + larangan penulis
  batch berikutnya pada hari yang sama.
- Tidak ada artikel dilaporkan selesai tanpa: gerbang mesin exit 0, publish live,
  QC pemeriksa terpisah lulus.
