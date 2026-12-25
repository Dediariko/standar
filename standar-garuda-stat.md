# Standar Garuda /stat — News Long Tail Otomatis

**Status: BERLAKU.** Ditetapkan pemilik 26 Desember 2026 ("Masukkan dalam standar stat di github"). Dokumen ini bagian dari standar Garuda /stat (stat.garuda.website); plan asalnya disusun dan disetujui di ruangan Garuda /stat pada tanggal yang sama. Setiap News long tail /stat wajib mengikuti mesin di bawah — tidak ada News di luar antrean.

Siap eksekusi. Sistem ini mengubah long tail keyword menjadi artikel News
yang menjawab satu pertanyaan spesifik, lalu mengalirkan pembaca ke halaman
statistik (kluster) dan, bila relevan, halaman layanan. News bukan duplikat
kluster: kluster = data lengkap yang hidup; News = satu angka/pertanyaan,
bertanggal, jurnalistik, multi-sumber.

## Prinsip terkunci

- Satu News = satu long tail = satu angka utama. Pertanyaan lain yang
  berdekatan dijawab di badan secukupnya, tidak diborong jadi daftar.
- Long tail diriset dulu, natural di badan; tidak ada stuffing, tidak ada
  kueri karangan. Setiap kueri target punya bukti sumber panen (di bawah).
- News ±1.000 kata, jurnalistik, tidak pernah satu sumber: perusahaan/
  lembaga resmi bilang X, sementara pihak bernama lain lewat media bernama
  mengungkap Y; sumber saling melengkapi atau berhadapan, disebut dan
  ditautkan di badan. Tanpa FAQ, tanpa seksi Referensi duplikat.
- Judul jurnalistik berisi angka, tanpa nama sumber di judul.
- Paragraf ≤35 kata. "Dampak bisnis Indonesia" hanya versi Indonesia.
- Foto nyata di badan berita bila memungkinkan, caption sumber; gambar
  unggulan close-up ekstrem, tanpa teks raksasa, WebP <102.400 byte.
- Tanggal terbit mengikuti tanggal data/peristiwa, bervariasi, tidak
  terlihat konten massal. Tidak memalsukan tanggal peristiwa.
- Angka utama menaut ke kluster statistiknya; kluster menaut balik ke News
  pada konteks yang sama. Satu tautan layanan alami hanya bila relevan di
  titik ketertarikan pembaca, tidak dipaksa.
- EN global tanpa seksi Indonesia; global EN wajib pasangan ID;
  Indonesia-spesifik boleh ID saja.
- Setiap News live: URL dishare di ruangan Garuda /stat per artikel.

## Mesin otomatis: 6 tahap

### Tahap 1 — Panen kueri (harian, otomatis)
Sumber panen, urut prioritas:
1. GSC properti stat.garuda.website: kueri impresi tinggi klik rendah,
   posisi 4–20, dan kueri yang mendarat di halaman yang salah intent.
2. "Orang lain juga menelusuri" + penelusuran terkait di SERP topik kluster
   (contoh nyata TikTok, 26 Des 2026, di antrean gelombang 1).
3. Pertanyaan "People also ask" topik kluster.
4. Kueri tahun lama ("…2024", "…2025", "dari tahun ke tahun") → diarahkan
   ke halaman arsip edisi tahunan, bukan News baru, kecuali ada angka baru.
5. Kalender rilis sumber primer: laporan kuartalan perusahaan, BPS, APJII,
   BI, OJK, PANDI, BSSN, Kemendag — angka baru = calon News hari itu juga.

Keluaran: baris antrean (skema di bawah), satu baris per kueri.

### Tahap 2 — Skor dan saring (otomatis, ambang tetap)
Skor 0–100: bukti permintaan (impresi GSC / kemunculan SERP) 40,
kedekatan intent dengan kluster yang sudah live 25, ketersediaan angka
primer bertanggal 25, nilai tautan (kluster + layanan relevan) 10.
- ≥70: masuk antrean produksi.
- 50–69: simpan, panen ulang minggu depan.
- <50: buang, catat alasan.
Saringan keras sebelum skor: duplikat intent dengan News/kluster live =
tolak; tidak ada angka primer = tolak; hanya panel tanpa label jujur = tolak.

### Tahap 3 — Keputusan bentuk (otomatis, aturan tetap)
- Ada angka/peristiwa baru bertanggal → **News baru**.
- Kueri sama, angka lama, belum terjawab di kluster → **seksi/FAQ kluster**,
  bukan News (hindari kanibalisasi).
- Kueri tahun lama → **arsip edisi tahunan** + tautan dari kluster.
- Kueri perbandingan dua metrik yang sering tertukar → News tabel
  metrik-tertukar (format yang sudah terbukti di /stat).

### Tahap 4 — Produksi (worker, pola tetap)
Struktur News: judul angka → verdict → konteks/definisi metrik →
perbandingan sumber → tabel metrik tertukar bila relevan → dampak bisnis
Indonesia (ID saja) → keputusan/penutup. Embed grafik angka utama,
foto nyata badan + caption, tautan kluster pada angka, satu tautan
layanan alami bila relevan. Pasangan EN/ID sesuai aturan bahasa.

### Tahap 5 — Gerbang QC (pemeriksa terpisah, bukan penulis)
Angka cocok sumber primer hari bangun; dua sumber bernama minimum;
paragraf ≤35; tanpa FAQ/Referensi duplikat; tanpa kata "jujur" tentang
kita; tanpa perintah "kutip" ke audiens; gambar decode + <102.400 byte;
mobile 390px terbaca, tabel proporsional; hreflang pasangan; tanggal
mengikuti data. Satu gagal = berhenti di artikel itu, perbaiki, baru lanjut.

### Tahap 6 — Publish, taut, ukur (otomatis + laporan)
Publish → taut dua arah News↔kluster → share URL di ruangan /stat →
catat di registri antrean (status live + URL). Ukur 28 hari: impresi/klik
kueri target di GSC, posisi, klik ke kluster, domain perujuk baru.
Kueri yang naik = pola diperluas ke kluster tetangga; yang datar dua
siklus = berhenti, catat, jangan dipaksa.

## Skema antrean (satu baris per kueri)

`kueri | bahasa | kluster_tujuan | bukti_panen | angka_utama | sumber_primer |
tanggal_data | skor | bentuk | status | url_live | hasil_28_hari`

Status: `panen → skor → produksi → qc → live → ukur → selesai/buang`.
Registri ini satu-satunya sumber kebenaran antrean; tidak ada News di luar
antrean.

## Gelombang 1 — antrean awal siap eksekusi

Dari screenshot SERP pemilik 26 Des 2026 (TikTok) + pola yang sama:

1. "Pengguna TikTok terbanyak di dunia 2026" — News peringkat negara,
   angka primer/panel berlabel, taut kluster statistik TikTok.
2. "Data pengguna TikTok di Indonesia 2026" — cek dulu: bila sudah
   terjawab kluster, bentuknya seksi/FAQ kluster, bukan News duplikat.
3. "Data statistik pengguna TikTok di Indonesia dari tahun ke tahun" —
   arsip edisi tahunan + tabel tren di kluster.
4. "Usia pengguna TikTok di Indonesia" (+ varian 2025) — News demografi
   bila ada data usia bertanggal baru; varian tahun lama ke arsip.
5. "Data pengguna TikTok We Are Social" — News perbandingan metrik:
   jangkauan iklan vs pengguna bulanan perusahaan, dua penggaris dilabeli,
   tanpa menjadikan kompetitor sumber headline.
6. "Jurnal tentang TikTok" — bukan News angka; jawab di kluster dengan
   seksi rujukan riset bertautan sumber primer, tangkap audiens kampus.

Lalu pola yang sama disapu ke kluster besar lain secara bergiliran:
Instagram, YouTube, Facebook, WhatsApp, ChatGPT/AI, e-commerce,
pinjaman online, QRIS — panen kueri tiap kluster, skor, antre.

## Ritme jalan otomatis

- Harian: panen GSC + kalender rilis; angka primer baru hari itu
  langsung masuk skor.
- Mingguan: panen SERP 3–5 kluster bergiliran; produksi antrean skor ≥70,
  urut skor tertinggi, satu per satu lewat gerbang QC.
- Bulanan: laporan 28 hari per News live; pola menang diperluas,
  pola datar dihentikan; antrean dibersihkan.
- Setiap live: URL dishare di ruangan /stat saat itu juga.

## Yang tidak dilakukan sistem ini

- Tidak membuat News dari kueri karangan atau volume tebakan.
- Tidak menduplikat kluster jadi News, tidak mengkanibal kata kunci kluster.
- Tidak memakai DataReportal/kompetitor sebagai sumber headline;
  sumber primer setara atau lebih baik, panel dilabeli panel.
- Tidak publish massal serentak; tanggal mengikuti data, ritme manusiawi.
