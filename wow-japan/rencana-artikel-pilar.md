# Rencana Artikel Pilar — Wow Japan (wowjapan.asia)

**Disusun:** 29 November 2026 (R&D)
**Status:** RENCANA — belum ada draf ditulis, belum ada perubahan tema/situs, belum ada pesan ke room lain.
**Revisi:** 29 Nov 2026 (aturan ekor keyword pemilik + tier sub-cluster + perbaikan md5 pilot — lihat §12).
**Dasar:** Standar mutu pemilik 29 Nov ~04:25 ("Artikel harus lebih komprehensif, bernilai, lebih baik dan lebih lengkap dari yang pernah ada di internet"); pola artikel Garuda Journey; draf pilot Fushimi Inari Taisha; riset fitur blog wisata (`~/workspace/research_notes/fitur-blog-wisata-referensi-20261128-1920/report.md`); inventaris live dari sitemap + arsip kategori 29 Nov 2026.

## 1. Ringkasan eksekutif

- **10 pilar** (3 refresh dari artikel live, 7 baru), **68 cluster** (7 live, 1 pilot, 60 baru), dan **51 sub-cluster** (long-tail, semua baru) — total **129 artikel** dalam rencana.
- **Baru: 118 artikel** (7 pilar + 60 cluster + 51 sub-cluster). **Refresh: 10 artikel live.** **Pilot: 1** (Fushimi Inari, draf selesai, gate draf QC diminta).
- **5 artikel pertama:** (1) Fushimi Inari Taisha — instal sesudah gate; (2) Kyoto Travel Guide — pilar baru; (3) Kiyomizu-dera — cluster Kyoto; (4) Japan Travel Guide — refresh pilar P1 (hub); (5) Tokyo Travel Guide — pilar baru.
- **Pengerjaan dalam 4 gelombang + 3 sprint sub-cluster** (§8). Laju usulan 2–3 artikel/minggu (pilar/cluster) + 3–4/minggu (sprint sub-cluster) → program penuh ±10–11 bulan (putusan pemilik, §10; rincian di roadmap).
- **Satu temuan inventaris:** brief awal menyebut 8 artikel lama; verifikasi live menemukan **10 artikel kategori Guide** (ditambah 5 berita + 1 statistik = 16 post). Rencana ini memetakan ke-10 artikel Guide; tidak ada yang dikeluarkan (§3).

## 2. Standar mutu dan template artikel

### 2.1 Standar mutu (mengikat semua artikel, baru maupun refresh)

1. **Lebih lengkap dari yang pernah ada di internet** — jawab semua pertanyaan pemula; lampaui artikel peringkat atas pada keyword itu.
2. **Riset pembanding:** minimal 5 artikel peringkat atas dibaca per artikel; celahnya dicatat (seperti `catatan-riset.md` pilot) dan ditutup di draf.
3. **Fakta terverifikasi dari sumber primer + tahun** (situs resmi, JNTO, MOFA, operator kereta). Angka tanpa sumber primer TIDAK dipakai.
4. **Harga nyata + tahun cek.** Harga dicek ulang saat instal; harga dari sumber >1 tahun wajib verifikasi ulang.
5. **Tanpa pengisi.** Setiap bagian menjawab pertanyaan nyata pembaca.
6. **"How This Guide Was Checked"** di setiap artikel + daftar Referensi bertautan hidup.
7. **Foto nyata** (Wikimedia Commons CC / foto pemilik) — BUKAN ilustrasi AI sebagai foto tempat nyata. Atribusi CC (nama fotografer + lisensi + tautan sumber) WAJIB di field caption tiap gambar saat instal.
8. **Angka di artikel menaut dulu ke data sendiri** — artikel statistik situs (`japan-tourism-statistics-2026`) adalah sumber data internal; sumber luar hanya bila tidak ada data sendiri.

### 2.2 Aturan rumah yang berlaku

- **Judul SEO:** 4 unsur (angka + power word + focus keyword verbatim + janji), ≤60 karakter. Semua 78 judul dalam rencana ini SUDAH diverifikasi Python (§11): 78/78 lolos.
- **Slug = focus keyword** (huruf kecil, spasi → hubung, tanpa kata tambahan, tanpa angka/tahun). Berlaku penuh untuk artikel BARU. Untuk artikel LIVE yang slug-nya bukan keyword: **DIPUTUSKAN pemilik 29 Nov ~18:08 — slug DIPERTAHANKAN** (kelima slug live tetap, tanpa perubahan URL/redirect/gate ulang karena slug).
- **Meta description 140–160 karakter, memuat keyword verbatim; excerpt = meta persis.**
- **Keyword ditentukan di awal dari riset**, judul diturunkan dari keyword — bukan sebaliknya. Semua keyword di rencana ini diambil dari istilah yang terbukti dipakai pembanding peringkat atas / dicari pemula (§4).
- **Pilar dulu, baru cluster.** Cluster tidak ditulis sebelum pilarnya terbit (kecuali pilot Fushimi Inari yang sudah selesai sebelum pilar Kyoto — pilar Kyoto menjadi artikel ke-2 sesudah pilot).

### 2.3 Pola Garuda Journey per tipe artikel

| Tipe | Pola wajib |
|---|---|
| **Panduan atraksi** (contoh: pilot Fushimi Inari) | In Short; Info Destinasi; Cara ke Sana; Rincian Biaya; Peta Lokasi; Itinerary Harian (bila relevan); What Is; What Will You See; When Is Best; N Proven Tips; Etiket & Frasa; FAQ + schema; How This Guide Was Checked; Referensi |
| **Panduan kota** (Kyoto, Tokyo, Osaka, dst.) | In Short; Info Kota (basis, berapa hari, kapan); Cara ke Sana; Rincian Biaya; Peta Lokasi; N Proven Stops (per distrik); Where to Stay; Itinerary Harian; Etiket & Frasa; FAQ + schema; How This Guide Was Checked; Referensi |
| **Itinerary** (7/10/14 hari, dsb.) | In Short; Route at a Glance (tabel); Before You Go (checklist); Day 1..N (berwaktu + transport + biaya antar pemberhentian); Where to Stay; Rincian Biaya total; FAQ + schema; Referensi |
| **Panduan praktis** (visa, biaya, transport, uang) | In Short; Quick Answer; tabel perbandingan/biaya; langkah-langkah bernomor; FAQ + schema; Referensi |
| **Panduan makanan** | In Short; Dish Reference Table (hidangan / harga / kota terbaik); per hidangan (apa yang dipesan, di mana, harga); cara memesan; etiket makan; FAQ + schema; Referensi |

### 2.4 Aturan ekor keyword (pemilik 29 Nov ~05:01, mengikat)

- **Pilar = short-tail (1–3 kata):** topik luas — kota, negara, tema besar. Contoh: `kyoto travel guide`, `japan itinerary`, `mount fuji`.
- **Cluster = medium-tail (3–5 kata):** aspek spesifik — atraksi, rute, perbandingan. Contoh: `arashiyama bamboo grove`, `japan 10-day itinerary`, `suica vs pasmo`.
- **Sub-cluster = long-tail (5+ kata):** sangat spesifik — pertanyaan "how to / is it worth / best time", kombinasi asal–tujuan, "vs", "for first-timers". Contoh: `how to get to fushimi inari`, `is jr pass worth it`.
- **Pengecualian — proper noun:** nama tempat/atraksi sebagai nama diri (mis. `kiyomizu-dera`, `dotonbori`, `kinkaku-ji`, `jr pass`, `nijo castle`, `nishiki market`) inherently pendek tapi spesifik secara alamiah — tetap di tier cluster tanpa dipaksakan jadi 3–5 kata. Bila nama tempat bisa diperpanjang secara natural yang dicari orang (mis. `kinkaku-ji kyoto` — terbukti dari judul SERP), pakai bentuk itu. Perpanjangan yang diperiksa dan DITOLAK (SERP memakai nama telanjang sebagai bentuk dominan): `kiyomizu-dera`, `nijo castle`, `nishiki market` — tetap nama telanjang (lihat §12).
- **Keyword lama yang tergeser** (mis. `japan trip for beginners`, `what to eat in japan`, `mount fuji day trip from tokyo`) tidak hilang — tetap dipakai di badan artikel + meta sebagai frasa sekunder; tidak dijadikan artikel terpisah bila menduplikasi cakupan artikel yang sudah ada.
- **Keyword sub-cluster yang dipangkas:** frasa riset 8–10 kata tidak muat di judul ≤60 karakter bersama angka + power word + janji — keyword rencana memakai bentuk kepala yang natural dari query yang sama (mis. frasa riset "how to get to fushimi inari from kyoto station" → keyword `how to get to fushimi inari`); frasa riset lengkap dicatat di §6 agar dipakai di badan + FAQ. Pemangkasan hanya memotong ekor query, tidak mengganti maknanya.
- **Tahun di keyword:** keyword pertanyaan musiman ("is jr pass worth it in 2026") memakai bentuk tanpa tahun sebagai keyword (`is jr pass worth it`); tahunnya pindah ke judul. Slug tidak pernah memuat tahun.

**Catatan terbuka (bukan bagian rencana ini, menunggu putusan):** skema FAQ — Rank Math TIDAK aktif di situs; yang aktif SoraDigital SEO Optimizer; draf pilot membawa JSON-LD FAQPage lengkap. Putusan siapa yang mengeluarkan schema harus diambil sebelum instalasi pilot, dan berlaku untuk semua FAQ di rencana ini.

## 3. Inventaris artikel live (verifikasi 29 Nov 2026)

Sumber: sitemap `sseo-sitemap-post-post-1.xml` + arsip kategori `/category/guide/` (dibaca 29 Nov 2026). Total **16 post**: 10 Guide + 5 berita + 1 statistik.

### 3.1 Artikel Guide — 10 (cakupan refresh rencana ini)

| # | Judul live | URL | Terbit | Topik |
|---|---|---|---|---|
| 1 | Japan Trip Cost 2026: Flights, Hotels, JR Pass & Food | https://wowjapan.asia/japan-trip-cost/ | 22 Nov 2026 | Biaya perjalanan |
| 2 | Japan Visa 2026: Who Needs One, the New Fees, and How to Apply | https://wowjapan.asia/japan-visa/ | 22 Nov 2026 | Visa, eVISA, JESTA |
| 3 | Japan 7-Day Itinerary for First-Timers: Tokyo, Kyoto, Osaka | https://wowjapan.asia/japan-7-day-itinerary/ | 22 Nov 2026 | Itinerary 7 hari |
| 4 | Getting Around Japan: Trains, Buses, IC Cards & Shinkansen | https://wowjapan.asia/how-to-ride-trains-in-japan/ | 25 Nov 2026 | Transport dalam kota & antarkota |
| 5 | Japan Trip for Beginners: The Complete Guide 2026 | https://wowjapan.asia/japan-trip/ | 25 Nov 2026 | Panduan lengkap pemula (hub) |
| 6 | JR Pass 2026: Prices, How to Buy, and Is It Still Worth It? | https://wowjapan.asia/jr-pass-worth-it-2026/ | 25 Nov 2026 | JR Pass |
| 7 | Narita Airport to Tokyo: Trains, Bus & the Cheapest Route | https://wowjapan.asia/narita-airport-to-tokyo/ | 26 Nov 2026 | Transfer bandara Narita |
| 8 | Do You Need Cash in Japan? 5 Cash-Only Spots in 2026 | https://wowjapan.asia/cash-or-card-in-japan/ | 26 Nov 2026 | Tunai vs kartu |
| 9 | eSIM vs Pocket WiFi in Japan: 5 Questions That Decide It | https://wowjapan.asia/esim-vs-pocket-wifi-japan/ | 26 Nov 2026 | Konektivitas |
| 10 | Tax-Free Shopping in Japan: 5 Steps to Your Refund in 2026 | https://wowjapan.asia/tax-free-shopping-in-japan/ | 26 Nov 2026 | Belanja bebas pajak |

**Selisih jumlah:** brief awal menyebut 8 artikel lama; verifikasi live menemukan 10 artikel Guide. Kemungkinan 2 artikel dihitung belakangan (4 artikel terbit 26 Nov). Rencana ini memetakan ke-10-nya — tidak ada yang dikeluarkan, tidak ada yang diasumsikan hilang.

**Judul live vs aturan 4 unsur:** 0 dari 10 judul live memenuhi keempat unsur (angka + power word + keyword verbatim + janji). Semuanya diusulkan judul baru di §6–§7 — perubahan judul artikel live adalah putusan pemilik (§10), terutama karena sebagian sudah terindeks (contoh: "Japan Trip for Beginners" sudah muncul di 3 besar hasil pencarian "japan travel guide for beginners").

### 3.2 Di luar cakupan refresh ini (dicatat, tidak dihapus)

- **Berita (5):** Japan–Taiwan Top Spending Market 2026; Japan Tourism Record 2025; Japan Visitor Spending Record 2025; Japan–China Visitors Fall 2026; Japan Foreign Guest Nights 2025. Berita mengikuti aturan berita (bukan standar panduan); tidak di-refresh ke pola Garuda Journey.
- **Statistik (1):** Japan Tourism Statistics 2026 (`japan-tourism-statistics-2026`). Bukan panduan; ini adalah **sumber data internal** situs — angka-angka di artikel panduan menaut ke sini dulu (§2.1 butir 8).

## 4. Riset pesaing — struktur pilar dan demand pemula

### 4.1 Struktur pilar yang dipakai pesaing

| Situs | Struktur pilar | Yang ditiru Wow Japan |
|---|---|---|
| **japan-guide.com** | Destinations (9 region → kota) + Interests (Food, Temples, Shrines, Castles, Onsen, Hiking, Cherry Blossoms, Autumn Colors, Snow) + Plan a Trip (Before You Go, Transportation, Accommodation, Itinerary Ideas, Etiquette). Tiap atraksi: kotak info (Hours/Closed/Admission/Duration) + akses eksak (nomor bus, menit, yen). | Arsitektur hub: region → kota → atraksi; kotak info + akses eksak sebagai field wajib |
| **Inside Kyoto** | Satu kota, dalam: hub cards (Itineraries 1–5 hari, First Time in Kyoto, Ryokan, Hotels, Restaurants, Best Time, Districts, Map, Where to Stay, Packing List, Things to Do, Daytrips, Eating by dish, Getting Around, SIM/Wifi, Visa, Insurance). | Model kedalaman satu kota — ini yang ditiru Pilar Kyoto/Tokyo/Osaka |
| **Nomadic Matt** | Panduan negara ber-template tetap: Top 5 → Other Things (17) → Money-Saving Tips → How to Get Around (per moda + harga) → Best Booking Resources → Related. | Urutan bagian tetap pada panduan kota/negara |
| **The Planet D** | Fast Facts → Things to See/Do → Budgeting by tier → Getting Around → When to Go → Where to Stay → What to Pack → Booking Resources. | Fast Facts + budget per tier + packing — diadopsi ke pola kota |
| **Lonely Planet** | 51 destinasi Jepang; isi panduan: Top 25 / Need to Know / First Time Japan / Month by Month / Itineraries / Travel with Children / Eat & Drink / Japan on a Budget / Hiking / Onsen / Regions at a Glance. 5 itinerary: Golden Route 10 hari, Nagano/Alps 10 hari, Shikoku 10 hari, Kyushu 10 hari, Hokkaido 14 hari. | Taksonomi region → kota; itinerary sebagai pilar sendiri |
| **Pesaing baru 2026** (terlihat di SERP) | japan-atlas.com (First Time in Japan hub + food guide + etiquette guide); traveldojo.com; psstjapan.com; japanrealguide.com (itinerary 7/10/14 hari); journeycities.com (Kyoto guide); selfguidejapan.com (Osaka); explore.osaka (Dotonbori). | Bukti demand masih tumbuh; pesaing baru memakai template yang sama — keunggulan Wow Japan harus di kedalaman fakta + harga terverifikasi, bukan di format |

### 4.2 Demand pemula yang terverifikasi dari SERP (29 Nov 2026)

- **Hub pemula:** "japan trip for beginners" / "first trip to japan" — artikel live Wow Japan sudah di 3 besar; rute klasik Tokyo–Kyoto–Osaka, 7–14 hari, 2 basis hotel.
- **Kyoto:** Fushimi Inari, Kiyomizu-dera, Gion/Higashiyama, Kinkaku-ji, Arashiyama, Nishiki Market, Nijo Castle; lama tinggal 2–5 hari; basis Downtown / Kyoto Station / Gion; KIX→Kyoto Haruka 75 menit.
- **Tokyo:** Senso-ji, Shibuya, Meiji/Harajuku, Shinjuku, Ginza, Akihabara, Skytree, teamLab; 3–5 hari; basis Shinjuku/Shibuya/Asakusa/Ueno; Narita vs Haneda; day trip Nikko/Kamakura/Hakone.
- **Osaka:** Dotonbori, Osaka Castle, Kuromon Market, Umeda Sky, Shinsekai, USJ; 2–3 hari; basis Namba/Umeda; day trip Kobe/Himeji.
- **Itinerary:** 7 hari (Tokyo 3, Kyoto 3, Osaka 1); 10 hari (+Hiroshima/Miyajima atau Hakone); 14 hari (+Himeji, Kurashiki, Naoshima, Kanazawa). Golden Route adalah rute baku.
- **Makanan:** ramen, sushi (kaiten + omakase), yakitori/izakaya, tempura, wagyu, udon/soba, kari, tonkatsu, okonomiyaki, takoyaki, matcha; Osaka = street food, Kyoto = kaiseki, Fukuoka = tonkotsu; konbini sebagai topik sendiri.
- **Mt Fuji & Hakone:** Kawaguchiko, Chureito Pagoda, Hakone Freepass, ropeway, Lake Ashi cruise, Owakudani; kereta Fuji Excursion; visibilitas Fuji 60–70% di musim dingin.
- **Musim:** sakura akhir Mar–awal Apr; koyo akhir Okt–Nov; hindari Golden Week & Obon; panduan bulan-per-bulan laku sebagai artikel sendiri.

## 5. Arsitektur pilar

```
                    P1 — First Trip to Japan (HUB, live)
                     /      |       |        |         \
                  P2      P3      P4       P5        P6 ... P10
                Kyoto   Tokyo   Osaka  Itineraries Transport ... Beyond
                 |       |       |        |         |
            cluster cluster cluster   cluster   cluster
          (atraksi) (atraksi) (atraksi) (rute)  (moda)
                 |
           sub-cluster (long-tail: how to / worth it / best time)
```

- **P1 adalah hub** — menaut ke semua pilar; setiap pilar menaut balik ke P1.
- **Setiap cluster menaut ke pilarnya** (disebut di In Short + tautan kontekstual pertama) dan ke hub bila relevan.
- **Itinerary menaut ke panduan atraksi/kota yang disebutnya** (contoh: 7-day → Fushimi Inari, Kiyomizu-dera, Senso-ji, Dotonbori).
- **Angka/statistik menaut ke artikel statistik situs** (`japan-tourism-statistics-2026`) dulu; sumber luar hanya bila tidak ada data sendiri.
- **Kategori (usulan, putusan pemilik):** tiap pilar menjadi satu kategori di bawah induk Guide — Kyoto, Tokyo, Osaka, Itineraries, Transport, Money, Food, Japan Trip, Fuji & Hakone, Beyond. URL artikel tidak berubah bila kategori ditambah.

## 6. Daftar pilar dan cluster

Format tiap baris: **Judul (karakter) — keyword — slug — status — cakupan/nilai lebih satu kalimat.**
Status: `PILOT` (draf selesai), `LIVE` (refresh), `BARU`.
Judul BARU sudah terverifikasi (§11). Judul LIVE yang diusulkan berubah ditandai `*` — perubahan judul/slug artikel live adalah putusan pemilik (§10).

### P1 — First Trip to Japan (HUB) — LIVE, refresh

- **Pilar:** "Japan Travel Guide: 7 Proven Steps to a Perfect First Trip" (58) — keyword `japan travel guide` — slug live `japan-trip` (≠ keyword baru; DIPERTAHANKAN (putusan pemilik 29 Nov ~18:08)) — LIVE* — Hub pemula: 7 langkah perencanaan (visa → musim → anggaran → rute → menginap → transport → berangkat), menaut ke semua pilar. Nilai lebih: satu halaman menjawab tiga keputusan pertama (kapan, berapa, di mana menginap) dengan harga 2026 + sumber resmi — pesaing (japan-atlas, traveldojo) memisahnya ke banyak halaman. (Frasa lama `japan trip for beginners` tetap dipakai di badan + meta sebagai frasa sekunder.)
- Cluster:
  - "Japan Visa Requirements: 5 Proven Facts Before You Apply" (56) — `japan visa requirements` — slug live `japan-visa` (≠ keyword baru; DIPERTAHANKAN (putusan pemilik 29 Nov ~18:08)) — LIVE* — Visa, eVISA, JESTA, biaya baru 1 Jul 2026 + daftar bebas visa per kewarganegaraan.
  - "eSIM vs Pocket WiFi Japan: 5 Proven Tests to Pick Yours" (55) — `esim vs pocket wifi japan` — `esim-vs-pocket-wifi-japan` — LIVE* — Perbandingan biaya 7 hari eSIM vs pocket WiFi vs SIM fisik + 5 pertanyaan penentu.
  - "Best Time to Visit Japan: 4 Proven Seasons to Pick From" (55) — `best time to visit japan` — `best-time-to-visit-japan` — BARU — Bulan-per-bulan: sakura, koyo, hujan, panas, harga + keramaian; tanggal 2026–2027 dari prakiraan resmi.
  - "Japan Packing List: 15 Proven Essentials to Pack Light" (54) — `japan packing list` — `japan-packing-list` — BARU — Daftar per kategori (dokumen, pakaian, teknologi, toiletries) + ekstra khusus Jepang (dompet koin, handuk kecil, penutup tato, uang tunai).
  - "Japan Etiquette Rules: 10 Proven Ways to Avoid Embarrassment" (60) — `japan etiquette rules` — `japan-etiquette-rules` — BARU — Etiket yang ditakuti pemula (onsen, sepatu, kereta, kuil, tidak ada tip) + tabel frasa.
  - "Where to Stay in Japan: 5 Proven Bases for First-Timers" (55) — `where to stay in japan` — `where-to-stay-in-japan` — BARU — 5 basis (Tokyo, Kyoto, Osaka, Hakone, Hiroshima) + kapan pindah basis dan kapan tidak.

### P2 — Kyoto Travel Guide — BARU (pilar)

- **Pilar:** "Kyoto Travel Guide: 10 Proven Stops for First-Timers" (52) — keyword `kyoto travel guide` — slug `kyoto-travel-guide` — BARU — 10 pemberhentian wajib per distrik + berapa hari + di mana menginap + kapan pergi. Nilai lebih: pengelompokan per distrik (Higashiyama, Arashiyama, Fushimi, Central/North) dengan waktu tempuh antar-distrik — pesaing (Klook, GetYourGuide) menyusun per ketenaran, bukan per geografi.
- Cluster:
  - "Fushimi Inari Taisha: 7 Proven Tips for First-Time Visitors" (59) — `fushimi inari taisha` — `fushimi-inari-taisha` — PILOT — Draf selesai 2.646 kata, md5 final `dc9a33f5c879740bbde21bda53e8a04c`; gate draf QC diminta (menunggu verdict).
  - "Kiyomizu-dera: 7 Proven Tips for First-Time Visitors" (51) — `kiyomizu-dera` — `kiyomizu-dera` — BARU — Walk-through lereng Higashiyama + Sannenzaka/Ninenzaka + jam buka 06:00 + harga ¥500.
  - "Arashiyama Bamboo Grove: 5 Proven Tips to Beat the Crowds" (57) — `arashiyama bamboo grove` — `arashiyama-bamboo-grove` — BARU — Datang sebelum 07:30 + rute Tenryu-ji → Togetsukyo → Monkey Park.
  - "Gion Kyoto: 5 Proven Ways to See Geisha Culture" (47) — `gion kyoto` — `gion-kyoto` — BARU — Hanamikoji + Shirakawa + Pontocho malam hari + aturan foto + etiket Gion.
  - "Kinkaku-ji Kyoto: 5 Proven Tips for First-Timers" (48) — `kinkaku-ji kyoto` — `kinkaku-ji-kyoto` — BARU — Golden Pavilion + kolam + tiket ¥500 + kombinasi rute Kyoto utara. ("Golden Pavilion" tetap di badan sebagai frasa kedua.)
  - "Nijo Castle: 5 Proven Tips for First-Time Visitors" (50) — `nijo castle` — `nijo-castle` — BARU — Lantai nightingale + taman + kombinasi dengan Kyoto utara.
  - "Nishiki Market: 7 Proven Foods to Try in Kyoto" (46) — `nishiki market` — `nishiki-market` — BARU — 7 makanan yang dipesan di mana + harga per porsi (kartu makanan Kyoto).
  - "Kyoto 3-Day Itinerary: 3 Proven Days Without the Rush" (53) — `kyoto 3-day itinerary` — `kyoto-3-day-itinerary` — BARU — 3 hari per distrik (timur–barat–tengah) + jam berangkat 06:00–07:00.
  - "Where to Stay in Kyoto: 5 Proven Areas for First-Timers" (55) — `where to stay in kyoto` — `where-to-stay-in-kyoto` — BARU — Downtown vs Kyoto Station vs Gion + harga per area.
  - "Nara Day Trip From Kyoto: 5 Proven Stops in One Day" (51) — `nara day trip from kyoto` — `nara-day-trip-from-kyoto` — BARU — Todai-ji + rusa + Kasuga + kereta 45 menit + biaya.
  - "Uji Day Trip From Kyoto: 5 Proven Tastes of Matcha Town" (55) — `uji day trip from kyoto` — `uji-day-trip-from-kyoto` — BARU — Matcha + Byodo-in + jalan tepi sungai; day trip setengah hari.

### P3 — Tokyo Travel Guide — BARU (pilar)

- **Pilar:** "Tokyo Travel Guide: 10 Proven Stops for First-Timers" (52) — keyword `tokyo travel guide` — slug `tokyo-travel-guide` — BARU — 10 pemberhentian + berapa hari (3–5) + basis menginap + Narita vs Haneda. Nilai lebih: rute 1 hari "trio wajib" (Senso-ji → Shibuya/Harajuku → Shinjuku) yang mengalir mengikuti jalur kereta — pesaing (explorejapannow, tokyo-app) memberi daftar, bukan rute.
- Cluster:
  - "Senso-ji Temple: 7 Proven Tips for First-Time Visitors" (54) — `senso-ji temple` — `senso-ji-temple` — BARU — Datang 08:30 + Nakamise + pagoda + kombinasi Ueno.
  - "Shibuya Crossing: 5 Proven Tips for First-Time Visitors" (55) — `shibuya crossing` — `shibuya-crossing` — BARU — Penyeberangan + Hachiko + Shibuya Sky + waktu terbaik.
  - "Meiji Shrine: 5 Proven Tips for First-Time Visitors" (51) — `meiji shrine` — `meiji-shrine` — BARU — Hutan + torii + Harajuku + Takeshita + Yoyogi.
  - "Things to Do in Shinjuku: 7 Proven Stops at Night" (50) — `things to do in shinjuku` — `things-to-do-in-shinjuku` — BARU — Omoide Yokocho + Kabukicho + observasi + makan malam.
  - "teamLab Borderless: 5 Proven Tips Before You Book" (49) — `teamlab borderless` — `teamlab-borderless` — BARU — Tiket timed-entry + berapa lama + Planets vs Borderless.
  - "Tokyo 3-Day Itinerary: 3 Proven Days Without the Rush" (53) — `tokyo 3-day itinerary` — `tokyo-3-day-itinerary` — BARU — 3 hari: Asakusa/Ueno, Shibuya/Harajuku/Shinjuku, Ginza/Akihabara.
  - "Tokyo 5-Day Itinerary: 5 Proven Days, One Base, Zero Stress" (58) — `tokyo 5-day itinerary` — `tokyo-5-day-itinerary` — BARU — 5 hari satu basis + day trip Nikko/Kamakura.
  - "Where to Stay in Tokyo: 5 Proven Areas for First-Timers" (55) — `where to stay in tokyo` — `where-to-stay-in-tokyo` — BARU — Shinjuku vs Shibuya vs Asakusa vs Ueno + harga per area.
  - "Nikko Day Trip From Tokyo: 5 Proven Stops in One Day" (53) — `nikko day trip from tokyo` — `nikko-day-trip-from-tokyo` — BARU — Toshogu + air terjun + kereta 2 jam + biaya.
  - "Kamakura Day Trip From Tokyo: 5 Proven Stops in One Day" (56) — `kamakura day trip from tokyo` — `kamakura-day-trip-from-tokyo` — BARU — Buddha raksasa + Hasedera + Enoden + pantai.

### P4 — Osaka Travel Guide — BARU (pilar)

- **Pilar:** "Osaka Travel Guide: 7 Proven Stops for First-Timers" (51) — keyword `osaka travel guide` — slug `osaka-travel-guide` — BARU — 7 pemberhentian + 2–3 hari + basis Namba/Umeda. Nilai lebih: Osaka sebagai "dapur Jepang" — panduan ini memisahkan makan dari jalan-jalan (peta makanan vs peta sights) — pesaing (Klook, selfguidejapan) mencampurnya.
- Cluster:
  - "Dotonbori: 7 Proven Foods to Eat After Dark" (42) — `dotonbori` — `dotonbori` — BARU — 7 makanan + Glico + river cruise + jam terbaik (18:00–21:00 hari kerja).
  - "Osaka Castle: 5 Proven Tips for First-Time Visitors" (51) — `osaka castle` — `osaka-castle` — BARU — Tiket ¥1.200 + taman + kombinasi Kuromon.
  - "Kuromon Market: 7 Proven Foods to Try in Osaka" (47) — `kuromon market` — `kuromon-market` — BARU — 7 makanan per stan + harga.
  - "Universal Studios Japan: 7 Proven Tips to Skip the Lines" (56) — `universal studios japan` — `universal-studios-japan` — BARU — Sehari penuh + Express Pass + Super Nintendo World + harga 2026.
  - "Osaka 2-Day Itinerary: 2 Proven Days of Food and Castles" (55) — `osaka 2-day itinerary` — `osaka-2-day-itinerary` — BARU — Hari 1 klasik, hari 2 USJ atau day trip.
  - "Where to Stay in Osaka: 5 Proven Areas for First-Timers" (55) — `where to stay in osaka` — `where-to-stay-in-osaka` — BARU — Namba vs Umeda + harga.
  - "Kobe Day Trip From Osaka: 5 Proven Stops in One Day" (50) — `kobe day trip from osaka` — `kobe-day-trip-from-osaka` — BARU — Daging Kobe + pelabuhan + kereta 30 menit.
  - "Himeji Day Trip From Osaka: 5 Proven Hours at the Castle" (54) — `himeji day trip from osaka` — `himeji-day-trip-from-osaka` — BARU — Kastil Himeji + taman Koko-en + shinkansen 30 menit.

### P5 — Japan Itineraries — BARU (pilar)

- **Pilar:** "Japan Itinerary: 7 Proven Days Across Tokyo and Kyoto" (53) — keyword `japan itinerary` — slug `japan-itinerary` — BARU — Hub rute: 7 hari sebagai rute inti + 5/10/14 hari + musiman. Nilai lebih: satu halaman membandingkan semua durasi dalam satu tabel (hari per kota, biaya, untuk siapa) — pesaing (psstjapan, loveyoutrips, japanrealguide) masing-masing hanya satu durasi.
- Cluster:
  - "Japan 7-Day Itinerary: 7 Proven Days in Tokyo and Kyoto" (55) — `japan 7-day itinerary` — `japan-7-day-itinerary` — LIVE* — Refresh: rute Tokyo 3 + Kyoto 3 + Osaka 1 + tautan ke panduan atraksi.
  - "Japan 10-Day Itinerary: 10 Proven Days With Hiroshima" (53) — `japan 10-day itinerary` — `japan-10-day-itinerary` — BARU — 7 hari + Hiroshima/Miyajima 3 hari.
  - "Japan 14-Day Itinerary: 14 Proven Days at a Slow Pace" (53) — `japan 14-day itinerary` — `japan-14-day-itinerary` — BARU — + Himeji, Kurashiki, Naoshima, Kanazawa.
  - "Japan 5-Day Itinerary: 5 Proven Days for a Short Trip" (52) — `japan 5-day itinerary` — `japan-5-day-itinerary` — BARU — Tokyo 2 + Kyoto 2 + Osaka 1; untuk cuti pendek.
  - "Japan Cherry Blossom Itinerary: 7 Proven Sakura Days" (52) — `japan cherry blossom itinerary` — `japan-cherry-blossom-itinerary` — BARU — Musiman: terbit sebelum Maret; rute mengikuti prakiraan mekar.
  - "Japan Autumn Itinerary: 7 Proven Days in Maple Season" (54) — `japan autumn itinerary` — `japan-autumn-itinerary` — BARU — Musiman: terbit sebelum Oktober; koyo Kyoto–Nikko.

### P6 — Getting Around Japan (Transport) — LIVE, refresh jadi pilar

- **Pilar:** "Getting Around Japan: 5 Proven Ways to Ride Like a Local" (56) — keyword `getting around japan` — slug live `how-to-ride-trains-in-japan` (≠ keyword; DIPERTAHANKAN (putusan pemilik 29 Nov ~18:08)) — LIVE* — 5 moda (kereta, shinkansen, bus, IC card, taksi/mobil) + aturan bagasi 160 cm + biaya per moda. Nilai lebih: satu tabel "moda apa untuk jarak apa" + harga 2026 — pesaing (Nomadic Matt) memberi harga per moda tanpa tabel keputusan.
- Cluster:
  - "JR Pass 2026: 5 Proven Itineraries That Pay for It" (50) — `jr pass` — slug live `jr-pass-worth-it-2026` (≠ keyword; DIPERTAHANKAN (putusan pemilik 29 Nov ~18:08)) — LIVE* — 5 itinerary berhitung (kapan untung, kapan rugi) + harga ¥50.000/¥53.000 + cara beli.
  - "Narita Airport to Tokyo: 6 Proven Ways to Ride for Less" (54) — `narita airport to tokyo` — `narita-airport-to-tokyo` — LIVE* — 6 cara (N'EX, Skyliner, bus, Main Line, taksi, gabungan) + harga + waktu.
  - "How to Ride Shinkansen: 7 Proven Tips to Travel Stress-Free" (59) — `how to ride shinkansen` — `how-to-ride-shinkansen` — BARU — Reservasi kursi + bagasi besar + Nozomi vs Hikari vs Kodama + harga Tokyo–Kyoto ¥14.170.
  - "Suica vs Pasmo: 5 Proven Answers Before You Tap" (47) — `suica vs pasmo` — `suica-vs-pasmo` — BARU — Perbedaan + cara beli + Apple Wallet + refund.
  - "Haneda Airport to Tokyo: 5 Proven Ways to Ride for Less" (54) — `haneda airport to tokyo` — `haneda-airport-to-tokyo` — BARU — Monorel, Keikyu, bus, taksi + 30 menit ke pusat kota.
  - "Renting a Car in Japan: 5 Proven Rules to Drive Safely" (52) — `renting a car in japan` — `renting-a-car-in-japan` — BARU — SIM internasional + ETC + parkir + aturan kiri.

### P7 — Japan Trip Cost & Money — LIVE, refresh jadi pilar

- **Pilar:** "Japan Trip Cost: 5 Proven Budgets for Every Traveler" (52) — keyword `japan trip cost` — slug `japan-trip-cost` — LIVE* — 5 tingkat anggaran (hemat–nyaman) + tabel biaya harian + jebakan dua harga JR Pass. Nilai lebih: anggaran dihitung dari survei JTA (¥228.782 per trip, 9,5 malam) + harga 2026 terverifikasi — pesaing memberi kisaran tanpa sumber.
- Cluster:
  - "Cash in Japan: 5 Proven Cash-Only Spots to Plan For" (49) — `cash in japan` — slug live `cash-or-card-in-japan` (≠ keyword; DIPERTAHANKAN (putusan pemilik 29 Nov ~18:08)) — LIVE* — 5 tempat tunai (kuil, restoran kecil, bus pedesaan) + ATM + batas tarik + berapa bawa.
  - "Tax-Free Shopping in Japan: 5 Proven Steps to Your Refund" (56) — `tax-free shopping in japan` — `tax-free-shopping-in-japan` — LIVE* — 5 langkah + aturan ¥5.000 + refund di bandara (sistem baru: bayar penuh lalu klaim).
  - "Japan on a Budget: 10 Proven Ways to Spend Less Daily" (52) — `japan on a budget` — `japan-on-a-budget` — BARU — 10 cara hemat (konbini, pass, penginapan, atraksi gratis) + anggaran harian ¥7.000–¥12.000.
  - "ATM in Japan: 5 Proven Ways to Get Yen Without Fees" (50) — `atm in japan` — `atm-in-japan` — BARU — 7-Eleven vs Japan Post vs limit + kartu yang diterima.

### P8 — Japanese Food — BARU (pilar)

- **Pilar:** "Japanese Food: 15 Proven Dishes to Try on Your First Trip" (57) — keyword `japanese food` — slug `japanese-food` — BARU — 15 hidangan wajib + tabel referensi (hidangan/harga/kota terbaik) + cara pesan + etiket. Nilai lebih: tiap hidangan punya harga + kota terbaik + di mana — pesaing (foodinjapan.org, japan-atlas) memberi daftar tanpa peta harga-kota yang konsisten. (Frasa lama `what to eat in japan` tetap dipakai di badan + meta sebagai frasa sekunder.)
- Cluster:
  - "Ramen in Japan: 7 Proven Styles to Slurp Like a Local" (53) — `ramen in japan` — `ramen-in-japan` — BARU — 4 kuah (tonkotsu/shoyu/miso/shio) + regional + mesin tiket + harga ¥800–¥1.500.
  - "Sushi in Japan: 7 Proven Ways to Eat It Without Stress" (54) — `sushi in japan` — `sushi-in-japan` — BARU — Kaiten vs counter vs omakase + harga per piring + etiket.
  - "Osaka Street Food: 7 Proven Dishes to Eat in Dotonbori" (53) — `osaka street food` — `osaka-street-food` — BARU — Takoyaki, okonomiyaki, kushikatsu + stan + harga.
  - "What to Eat in Kyoto: 7 Proven Dishes Beyond Kaiseki Prices" (59) — `what to eat in kyoto` — `what-to-eat-in-kyoto` — BARU — Kaiseki (makan siang lebih murah) + yudofu + matcha + Nishiki.
  - "Vegetarian in Japan: 7 Proven Ways to Eat Well Daily" (51) — `vegetarian in japan` — `vegetarian-in-japan` — BARU — Shojin ryori + kartu frasa diet + konbini + restoran ramah vegetarian.
  - "Konbini Food in Japan: 10 Proven Buys for Cheap Meals" (53) — `konbini food in japan` — `konbini-food-in-japan` — BARU — 10 pembelian (onigiri ¥120–¥180 dst.) + sehari makan ¥1.200–¥1.800.
  - "Japan Izakaya Guide: 7 Proven Rules to Order Like a Regular" (59) — `japan izakaya guide` — `japan-izakaya-guide` — BARU — Yakitori, karaage, bir + cara pesan + biaya ¥2.500–¥5.000.
  - "Matcha in Japan: 5 Proven Ways to Taste It Beyond Kyoto" (53) — `matcha in japan` — `matcha-in-japan` — BARU — Uji vs Kyoto vs Tokyo + upacara vs kafe + harga.

### P9 — Mount Fuji & Hakone — BARU (pilar)

- **Pilar:** "Mount Fuji: 7 Proven Ways to See It From Tokyo" (46) — keyword `mount fuji` — slug `mount-fuji` — BARU — 7 cara melihat Fuji dari Tokyo (kereta Fuji Excursion, bus, tur, Hakone loop, Kawaguchiko, 5th Station, Chureito) + kapan terlihat (60–70% musim dingin) + ringkasan mendaki (taut ke cluster). Nilai lebih: keputusan "Kawaguchiko atau Hakone?" + rencana cadangan bila Fuji tertutup awan — pesaing (honestcore, tokyotravel) memberi daftar tanpa rencana cadangan. (Frasa lama `mount fuji day trip from tokyo` tetap dipakai di badan + meta sebagai frasa sekunder; tidak dijadikan sub-cluster — menduplikasi cakupan pilar.)
- Cluster:
  - "Lake Kawaguchiko: 5 Proven Views of Mount Fuji" (46) — `lake kawaguchiko` — `lake-kawaguchiko` — BARU — 5 titik pandang + kereta/bus + biaya.
  - "Chureito Pagoda: 5 Proven Tips for the Perfect Photo" (51) — `chureito pagoda` — `chureito-pagoda` — BARU — Tangga 400 anak + jam terbaik + keramaian.
  - "Hakone Day Trip From Tokyo: 7 Proven Stops in One Day" (52) — `hakone day trip from tokyo` — `hakone-day-trip-from-tokyo` — BARU — Loop klasik (Romancecar → Tozan → ropeway Owakudani → kapal Ashi → kuil) + Freepass.
  - "Climbing Mount Fuji: 7 Proven Tips for First-Time Climbers" (56) — `climbing mount fuji` — `climbing-mount-fuji` — BARU — Musiman (Jul–Sep): jalur, reservasi pondok, ketinggian, biaya; terbit sebelum Juli.

### P10 — Japan Hidden Gems — BARU (pilar)

- **Pilar:** "Japan Hidden Gems: 5 Proven Stops Beyond the Crowds" (51) — keyword `japan hidden gems` — slug `japan-hidden-gems` — BARU — 5 destinasi di luar Golden Route + kapan pergi + cara ke sana. Nilai lebih: tiap destinasi dinilai "sepadan berapa hari" + biaya tambahan dari rute baku — pesaing (Lonely Planet) memberi rute tanpa harga keputusan. (Frasa lama `japan off the beaten path` tetap dipakai di badan + meta sebagai frasa sekunder. CATATAN: "hidden gem" dilarang di badan artikel untuk satu tempat — lihat §12.)
- Cluster:
  - "Hiroshima and Miyajima: 5 Proven Stops in Two Days" (49) — `hiroshima and miyajima` — `hiroshima-and-miyajima` — BARU — Peace Memorial + Itsukushima + Misen + shinkansen 1,5 jam.
  - "Hokkaido Travel Guide: 7 Proven Stops for First-Timers" (53) — `hokkaido travel guide` — `hokkaido-travel-guide` — BARU — Sapporo, salju, bunga, makanan + kapan pergi.
  - "Takayama and Shirakawa-go: 5 Proven Days in Old Japan" (53) — `takayama and shirakawa-go` — `takayama-and-shirakawa-go` — BARU — Kota tua + gassho-zukuri + bus dari Nagoya/Takayama.
  - "Kanazawa Travel Guide: 5 Proven Stops for First-Timers" (52) — `kanazawa travel guide` — `kanazawa-travel-guide` — BARU — Kenroku-en + distrik samurai + pasar Omicho.
  - "Okinawa Travel Guide: 5 Proven Stops for First-Timers" (51) — `okinawa travel guide` — `okinawa-travel-guide` — BARU — Pantai + Shuri + makanan + penerbangan domestik.

### Sub-cluster — tier ke-3 (long-tail, 51 artikel)

**Aturan tier ini:** keyword long-tail 5+ kata, dari riset SERP nyata 29 Nov 2026 (22 query; laporan riset `/tmp/riset-subcluster-wow-japan.md`) — bukan karangan. Setiap sub-cluster menaut ke cluster induknya + pilarnya (§9); ditulis sesudah cluster induknya terbit; target 800–1.200 kata; pola: In Short + jawaban langsung + FAQ. Bila frasa riset (query lengkap) terlalu panjang untuk judul ≤60 karakter, keyword rencana memakai bentuk kepala yang natural dari query yang sama — frasa riset lengkap dicatat di bawah judul agar dipakai di badan + FAQ. Judul sudah terverifikasi Python (§11, Putaran 4): 51/51 lolos.

**Catatan overlap (dari riset):** (1) "best time to see mount fuji from tokyo" ditempatkan di bawah cluster Best Time (P1) karena bukti SERP-nya dari panduan Fuji — taut silang ke pilar P9; bila nanti ada cluster Fuji sendiri, pindah ke sana. (2) "how much money do you need for japan 7 days" beririsan dengan artikel live "Japan Trip Cost 2026" (P7) — cek kanibalisasi sebelum menulis: sub-cluster menjawab total 7 hari secara spesifik, pilar menjawab anggaran umum. (3) "is teamlab borderless worth it" TIDAK masuk riset ini (di luar 17 cluster) — kandidat backlog untuk cluster teamLab Borderless, belum terverifikasi SERP.

#### S1 — di bawah Fushimi Inari Taisha (P2, Gelombang 1; produksi Sprint S1)

- "How to Get to Fushimi Inari: 5 Proven Ways in 15 Minutes" (57) — `how to get to fushimi inari` — `how-to-get-to-fushimi-inari` — 5 cara dari Kyoto Station (JR Inari + Keihan) + waktu tempuh. Frasa riset: "how to get to fushimi inari from kyoto station".
- "How Long to Spend at Fushimi Inari: 3 Proven Plans" (51) — `how long to spend at fushimi inari` — `how-long-to-spend-at-fushimi-inari` — 3 rencana waktu (30–45 mnt Senbon Torii s.d. 2–3 jam full loop).
- "Is Fushimi Inari Worth Visiting? 7 Proven Reasons to Go" (55) — `is fushimi inari worth visiting` — `is-fushimi-inari-worth-visiting` — 7 alasan jujur (termasuk kapan TIDAK layak). Frasa riset: "is fushimi inari worth visiting for first timers".

#### S2 — di bawah Kiyomizu-dera (P2, Gelombang 1; produksi Sprint S1)

- "How to Get to Kiyomizu-dera: 5 Proven Routes From Kyoto" (56) — `how to get to kiyomizu-dera` — `how-to-get-to-kiyomizu-dera` — 5 rute dari Kyoto Station (bus 206/100 ke Gojozaka + jalan menanjak). Frasa riset: "how to get to kiyomizu-dera from kyoto station".
- "Best Time to Visit Kiyomizu-dera: 6 Proven Ways to Go Early" (60) — `best time to visit kiyomizu-dera` — `best-time-to-visit-kiyomizu-dera` — 6 cara menghindari keramaian (06.00–08.00 / sore). Frasa riset: "best time to visit kiyomizu-dera to avoid crowds".
- "How Long to Spend at Kiyomizu-dera: 3 Proven Plans" (50) — `how long to spend at kiyomizu-dera` — `how-long-to-spend-at-kiyomizu-dera` — 3 rencana (60–90 mnt area kuil s.d. setengah hari + Higashiyama). Frasa riset: "how long to spend at kiyomizu-dera temple".

#### S3 — di bawah Arashiyama Bamboo Grove (P2, Gelombang 2; produksi Sprint S2)

- "How to Get to Arashiyama Bamboo Grove: 5 Proven Routes" (55) — `how to get to arashiyama bamboo grove` — `how-to-get-to-arashiyama-bamboo-grove` — 5 rute dari Kyoto Station (JR Sagano ~15 mnt, ¥240). Frasa riset: "how to get to arashiyama bamboo grove from kyoto station".
- "Best Time to Visit Arashiyama Bamboo Grove: 7 Proven Tips" (57) — `best time to visit arashiyama bamboo grove` — `best-time-to-visit-arashiyama-bamboo-grove` — 7 tips waktu terbaik (sebelum 07.00 hari kerja). Frasa riset: "best time to visit arashiyama bamboo grove early morning".
- "How Long to Spend at Arashiyama Bamboo Grove: 3 Easy Plans" (59) — `how long to spend at arashiyama bamboo grove` — `how-long-to-spend-at-arashiyama-bamboo-grove` — 3 rencana (30 mnt jalur saja s.d. 3–4 jam sirkuit pagi).

#### S4 — di bawah Senso-ji Temple (P3, Gelombang 2; produksi Sprint S2)

- "How to Get to Senso-ji Temple: 5 Proven Routes From Tokyo" (58) — `how to get to senso-ji temple` — `how-to-get-to-senso-ji-temple` — 5 rute dari Tokyo Station (Yamanote ke Kanda + Ginza Line, ~20 mnt). Frasa riset: "how to get to senso-ji temple from tokyo station".
- "Best Time to Visit Senso-ji: 6 Proven Ways to Go Early" (55) — `best time to visit senso-ji` — `best-time-to-visit-senso-ji` — 6 cara menghindari keramaian (06.00–08.00 / sesudah gelap). Frasa riset: "best time to visit senso-ji temple to avoid crowds".
- "How to Pray at Senso-ji Temple: 5 Proven Steps for Visitors" (60) — `how to pray at senso-ji temple` — `how-to-pray-at-senso-ji-temple` — 5 langkah ritual (cuci tangan, dupa, persembahan, omikuji ¥100). Frasa riset: "how to pray at senso-ji temple as a visitor".

#### S5 — di bawah Shibuya Crossing (P3, Gelombang 2; produksi Sprint S2)

- "Best Time to Visit Shibuya Crossing at Night: 5 Proven Tips" (59) — `best time to visit shibuya crossing at night` — `best-time-to-visit-shibuya-crossing-at-night` — 5 tips waktu terbaik (rush hour 17.00–20.00 hari kerja).
- "How to Get to Shibuya Crossing: 3 Proven Exits" (47) — `how to get to shibuya crossing` — `how-to-get-to-shibuya-crossing` — 3 pintu keluar stasiun (Hachiko Exit langsung di depan). Frasa riset: "how to get to shibuya crossing from shibuya station".
- "Best Place to See Shibuya Crossing: 7 Proven Views" (51) — `best place to see shibuya crossing` — `best-place-to-see-shibuya-crossing` — 7 titik pandang dari atas (Hikarie Sky Lobby gratis, Starbucks, MAG's Park, Shibuya Sky). Frasa riset: "best place to see shibuya crossing from above".

#### S6 — di bawah Tokyo 3-Day Itinerary (P3, Gelombang 2; produksi Sprint S2)

- "Tokyo 3-Day Itinerary for First Time Visitors: 3 Proven Days" (60) — `tokyo 3-day itinerary for first time visitors` — `tokyo-3-day-itinerary-for-first-time-visitors` — 3 hari berwaktu dari Tokyo Station.
- "Is 3 Days Enough for Tokyo First Trip? 7 Proven Reasons" (57) — `is 3 days enough for tokyo first trip` — `is-3-days-enough-for-tokyo-first-trip` — 7 alasan 3 hari cukup (inti Tokyo) + kapan tambah hari.
- "Tokyo 3-Day Itinerary With Mount Fuji Day Trip: 5 Easy Tips" (60) — `tokyo 3-day itinerary with mount fuji day trip` — `tokyo-3-day-itinerary-with-mount-fuji-day-trip` — Hari ke-3 penuh Fuji/Kawaguchiko sebagai day trip.

#### S7 — di bawah Dotonbori (P4, Gelombang 2; produksi Sprint S2)

- "What to Eat in Dotonbori Osaka at Night: 7 Proven Foods" (55) — `what to eat in dotonbori osaka at night` — `what-to-eat-in-dotonbori-osaka-at-night` — 7 makanan malam di Dotonbori.
- "Best Food to Try in Dotonbori Osaka: 5 Proven Bites" (51) — `best food to try in dotonbori osaka` — `best-food-to-try-in-dotonbori-osaka` — 5 gigitan legendaris (takoyaki, okonomiyaki, kushikatsu).
- "Where to Eat Takoyaki in Dotonbori Osaka: 5 Proven Spots" (56) — `where to eat takoyaki in dotonbori osaka` — `where-to-eat-takoyaki-in-dotonbori-osaka` — 5 tempat takoyaki (Wanaka, Kukuru, Yoshino).

#### S8 — di bawah Osaka Castle (P4, Gelombang 2; produksi Sprint S2)

- "How Long to Spend at Osaka Castle: 3 Proven Plans" (50) — `how long to spend at osaka castle` — `how-long-to-spend-at-osaka-castle` — 3 rencana (1–3 jam).
- "Best Time to Visit Osaka Castle Cherry Blossom: 6 Easy Days" (60) — `best time to visit osaka castle cherry blossom` — `best-time-to-visit-osaka-castle-cherry-blossom` — 6 hari sakura (akhir Mar–awal Apr, Nishinomaru ~300–600 pohon).
- "Do You Need Tickets for Osaka Castle? 5 Proven Tips" (51) — `do you need tickets for osaka castle` — `do-you-need-tickets-for-osaka-castle` — 5 tips tiket (e-ticket hemat ~20–30 mnt saat sakura/akhir pekan). Frasa riset: "do you need tickets in advance for osaka castle".

#### S9 — di bawah Best Time to Visit Japan (P1, Gelombang 3; produksi Sprint S3)

- "Best Time to Visit Japan for Cherry Blossom: 7 Proven Weeks" (59) — `best time to visit japan for cherry blossom` — `best-time-to-visit-japan-for-cherry-blossom` — 7 minggu sakura (prakiraan mekar 2026: Tokyo ~27 Mar, Kyoto ~1 Apr).
- "Best Time to Visit Japan for First Timers: 5 Proven Windows" (60) — `best time to visit japan for first timers` — `best-time-to-visit-japan-for-first-timers` — 5 jendela ideal (akhir Mar–Apr sakura; Okt–Nov koyo). Frasa riset: "best time to visit japan for first time visitors".
- "Best Time to See Mount Fuji From Tokyo: 6 Proven Months" (55) — `best time to see mount fuji from tokyo` — `best-time-to-see-mount-fuji-from-tokyo` — 6 bulan visibilitas terbaik (Nov–Feb, pagi hari). Lihat catatan overlap (1) di atas.

#### S10 — di bawah Japan Packing List (P1, Gelombang 3; produksi Sprint S3)

- "What to Pack for Japan: 10 Proven Essentials" (45) — `what to pack for japan` — `what-to-pack-for-japan` — 10 barang esensial (sepatu jalan, daypack, payung lipat, power bank). Frasa riset: "what to pack for japan first time".
- "What to Pack for Japan in Winter: 7 Proven Essentials" (54) — `what to pack for japan in winter` — `what-to-pack-for-japan-in-winter` — 7 esensial musim dingin (thermal, layering).
- "What Not to Pack for Japan Trip: 7 Proven Items to Leave" (57) — `what not to pack for japan trip` — `what-not-to-pack-for-japan-trip` — 7 barang yang tidak perlu dibawa (drugstore Jepang lengkap).

#### S11 — di bawah Japan 10-Day Itinerary (P5, Gelombang 3; produksi Sprint S3)

- "Japan 10-Day Itinerary for First Timers: 10 Proven Days" (56) — `japan 10-day itinerary for first timers` — `japan-10-day-itinerary-for-first-timers` — 10 hari tanpa terburu-buru (Tokyo–Kyoto–Osaka). Frasa riset: "japan 10 day itinerary for first time visitors".
- "How Many Days Do You Need in Japan? 5 Proven Answers" (50) — `how many days do you need in japan` — `how-many-days-do-you-need-in-japan` — 5 jawaban (10 hari sweet spot pertama kali). Frasa riset: "how many days do you need in japan first trip".
- "Japan 10-Day Itinerary Tokyo Kyoto and Osaka: 7 Proven Stops" (60) — `japan 10-day itinerary tokyo kyoto and osaka` — `japan-10-day-itinerary-tokyo-kyoto-and-osaka` — 7 pemberhentian rute lurus (Tokyo 4 malam – Kyoto 4 – Osaka 1). Frasa riset: "japan 10 day itinerary tokyo kyoto and osaka".

#### S12 — di bawah Shinkansen (P6, Gelombang 3; produksi Sprint S3)

- "How to Ride Shinkansen for First Timers: 7 Proven Steps" (55) — `how to ride shinkansen for first timers` — `how-to-ride-shinkansen-for-first-timers` — 7 langkah (tiket, kursi, bagasi, etiket). Frasa riset: "how to ride shinkansen for first time visitors".
- "Shinkansen Reserved vs Non-Reserved Seats: 5 Proven Answers" (58) — `shinkansen reserved vs non-reserved seats` — `shinkansen-reserved-vs-non-reserved-seats` — 5 jawaban (reserved vs non-reserved vs Green). Frasa riset: "shinkansen reserved vs non-reserved seats explained".
- "How to Book Shinkansen Tickets Online: 6 Proven Steps" (53) — `how to book shinkansen tickets online` — `how-to-book-shinkansen-tickets-online` — 6 langkah booking (Smart-EX s.d. 1 tahun sebelumnya). Frasa riset: "how to book shinkansen tickets online in advance".

#### S13 — di bawah Suica vs Pasmo (P6, Gelombang 3; produksi Sprint S3)

- "Suica vs Pasmo Which One Should Tourists Get: 5 Proven Tips" (59) — `suica vs pasmo which one should tourists get` — `suica-vs-pasmo-which-one-should-tourists-get` — 5 tips memilih (termasuk Welcome Suica).
- "How to Get Suica Card at Narita Airport: 3 Proven Ways" (54) — `how to get suica card at narita airport` — `how-to-get-suica-card-at-narita-airport` — 3 cara (Welcome Suica di travel service center + mesin).
- "Welcome Suica vs Regular Suica: 7 Proven Differences" (51) — `welcome suica vs regular suica` — `welcome-suica-vs-regular-suica` — 7 perbedaan (28 hari tanpa deposit vs deposit ¥500, 10 tahun). Frasa riset: "welcome suica vs regular suica for short trip".

#### S14 — di bawah Japan on a Budget (P7, Gelombang 3; produksi Sprint S3)

- "How Much Does Japan Trip Cost Per Day? 3 Proven Budgets" (53) — `how much does japan trip cost per day` — `how-much-does-japan-trip-cost-per-day` — 3 anggaran harian (hemat ¥6.000–10.000, menengah ¥15.000–25.000).
- "How Much Money Do You Need for Japan 7 Days? 5 Proven Tricks" (59) — `how much money do you need for japan 7 days` — `how-much-money-do-you-need-for-japan-7-days` — 5 trik hemat 7 hari (backpacker ¥60.000–98.000/minggu). Lihat catatan overlap (2) di atas — cek kanibalisasi vs artikel live "Japan Trip Cost 2026".
- "Cheapest Time to Visit Japan to Save Money: 6 Proven Months" (59) — `cheapest time to visit japan to save money` — `cheapest-time-to-visit-japan-to-save-money` — 6 bulan termurah (Jan–Feb, Juni).

#### S15 — di bawah Ramen in Japan (P8, Gelombang 3; produksi Sprint S3)

- "How to Order Ramen in Japan for Beginners: 5 Proven Steps" (57) — `how to order ramen in japan for beginners` — `how-to-order-ramen-in-japan-for-beginners` — 5 langkah (mesin tiket, kustomisasi).
- "Best Ramen in Tokyo for First Timers: 6 Proven Bowls" (52) — `best ramen in tokyo for first timers` — `best-ramen-in-tokyo-for-first-timers` — 6 mangkuk (termasuk Ichiran untuk pemula bahasa). Frasa riset: "best ramen in tokyo for first time visitors".
- "Ichiran vs Ippudo Which Ramen Is Better: 5 Proven Reasons" (58) — `ichiran vs ippudo which ramen is better` — `ichiran-vs-ippudo-which-ramen-is-better` — 5 alasan memilih (pertanyaan yang "every first-timer asks"). Frasa riset: "ichiran vs ippudo which ramen is better for tourists".

#### S16 — di bawah JR Pass (P6, live; produksi Sprint S3)

- "Is JR Pass Worth It? 7 Proven Trips Tested for 2026" (48) — `is jr pass worth it` — `is-jr-pass-worth-it` — 7 perjalanan diuji hitungannya. Frasa riset: "is jr pass worth it in 2026" (tahun dipindah ke judul; slug tanpa tahun, §2.4).
- "JR Pass vs Single Tickets Which Is Cheaper: 5 Proven Routes" (59) — `jr pass vs single tickets which is cheaper` — `jr-pass-vs-single-tickets-which-is-cheaper` — 5 rute penghemat (loop Tokyo–Kyoto–Osaka: satuan ¥31.370 vs pass ¥50.000 — "skip the pass").
- "JR Pass Calculator for Tokyo Kyoto Osaka Trip: 3 Easy Steps" (59) — `jr pass calculator for tokyo kyoto osaka trip` — `jr-pass-calculator-for-tokyo-kyoto-osaka-trip` — kalkulator 3 langkah (Tokyo–Kyoto–Osaka + N'EX = ¥34.130 vs pass ¥50.000).

#### S17 — di bawah Narita Airport to Tokyo (P6, live; produksi Sprint S3)

- "How to Get From Narita Airport to Tokyo: 5 Proven Ways" (54) — `how to get from narita airport to tokyo` — `how-to-get-from-narita-airport-to-tokyo` — 5 cara dibandingkan (tercepat vs termurah).
- "Cheapest Way From Narita Airport to Tokyo: 5 Proven Routes" (58) — `cheapest way from narita airport to tokyo` — `cheapest-way-from-narita-airport-to-tokyo` — 5 rute termurah (Keisei Main Line ¥1.060 ke Ueno; bus dari ¥1.500).
- "Narita Express vs Keisei Skyliner: 5 Proven Facts" (49) — `narita express vs keisei skyliner` — `narita-express-vs-keisei-skyliner` — 5 fakta (N'EX 53 mnt ¥3.140 vs Skyliner 41 mnt ¥2.580 — Skyliner tercepat). Frasa riset: "narita express vs keisei skyliner which is faster".

#### Backlog — sub-cluster untuk 51 cluster Gelombang 4 (riset saat gelombang berjalan, Gelombang 5)

Cluster induk (per pilar): **P1** — Japan Visa Requirements, eSIM vs Pocket WiFi Japan, Japan Etiquette Rules, Where to Stay in Japan; **P2** — Gion Kyoto, Kinkaku-ji Kyoto, Nijo Castle, Nishiki Market, Kyoto 3-Day Itinerary, Where to Stay in Kyoto, Nara Day Trip From Kyoto, Uji Day Trip From Kyoto; **P3** — Meiji Shrine, Things to Do in Shinjuku, teamLab Borderless, Tokyo 5-Day Itinerary, Where to Stay in Tokyo, Nikko Day Trip From Tokyo, Kamakura Day Trip From Tokyo; **P4** — Kuromon Market, Universal Studios Japan, Osaka 2-Day Itinerary, Where to Stay in Osaka, Kobe Day Trip From Osaka, Himeji Day Trip From Osaka; **P5** — Japan 7-Day Itinerary, Japan 14-Day Itinerary, Japan 5-Day Itinerary, Japan Cherry Blossom Itinerary, Japan Autumn Itinerary; **P6** — Haneda Airport to Tokyo, Renting a Car in Japan; **P7** — Cash in Japan, Tax-Free Shopping in Japan, ATM in Japan; **P8** — Sushi in Japan, Osaka Street Food, What to Eat in Kyoto, Vegetarian in Japan, Konbini Food in Japan, Japan Izakaya Guide, Matcha in Japan; **P9** — Lake Kawaguchiko, Chureito Pagoda, Hakone Day Trip From Tokyo, Climbing Mount Fuji; **P10** — Hiroshima and Miyajima, Hokkaido Travel Guide, Takayama and Shirakawa-go, Kanazawa Travel Guide, Okinawa Travel Guide.

Kandidat yang sudah dicatat (belum terverifikasi SERP): "is teamlab borderless worth it" (teamLab Borderless). Judul + keyword sub-cluster backlog dibuat dari riset SERP saat Gelombang 5 berjalan — bukan sekarang.

## 7. Pemetaan 10 artikel lama

`REFRESH` = isi dipertahankan bila benar, lalu dilengkapi ke standar baru (pola §2.3 + fakta + harga dicek ulang + FAQ + Referensi). Bukan tulis ulang dari nol. `JUDUL*` = judul live diusulkan berubah (putusan pemilik). `SLUG≠` = slug live bukan keyword (URL dipertahankan dulu; perubahan slug = ubah URL + redirect + gate ulang → putusan pemilik).

| # | Artikel live (URL) | Masuk | Peran | Tindakan | Catatan slug/judul |
|---|---|---|---|---|---|
| 1 | Japan Trip for Beginners (japan-trip) | P1 | Pilar hub | REFRESH | SLUG≠ keyword baru `japan travel guide` (slug live `japan-trip`); JUDUL* |
| 2 | Japan Visa 2026 (japan-visa) | P1 | Cluster | REFRESH | SLUG≠ keyword baru `japan visa requirements` (slug live `japan-visa`); JUDUL* |
| 3 | eSIM vs Pocket WiFi (esim-vs-pocket-wifi-japan) | P1 | Cluster | REFRESH | Slug = keyword ✓; JUDUL* |
| 4 | Japan 7-Day Itinerary (japan-7-day-itinerary) | P5 | Cluster | REFRESH | Slug = keyword ✓; JUDUL* |
| 5 | Getting Around Japan (how-to-ride-trains-in-japan) | P6 | Pilar | REFRESH | SLUG≠ keyword `getting around japan`; JUDUL* |
| 6 | JR Pass 2026 (jr-pass-worth-it-2026) | P6 | Cluster | REFRESH | SLUG≠ keyword `jr pass` (tambahan kata + tahun); JUDUL* |
| 7 | Narita Airport to Tokyo (narita-airport-to-tokyo) | P6 | Cluster | REFRESH | Slug = keyword ✓; JUDUL* |
| 8 | Do You Need Cash in Japan? (cash-or-card-in-japan) | P7 | Cluster | REFRESH | SLUG≠ keyword `cash in japan`; JUDUL* |
| 9 | Tax-Free Shopping (tax-free-shopping-in-japan) | P7 | Cluster | REFRESH | Slug = keyword ✓; JUDUL* |
| 10 | Japan Trip Cost 2026 (japan-trip-cost) | P7 | Pilar | REFRESH | Slug = keyword ✓; JUDUL* |

**Ringkasan pemetaan:** 5 dari 10 slug sudah = keyword; 5 tidak (P1 hub, P1 visa, P6 pilar, P6 JR Pass, P7 cash) — kelima slug yang bukan keyword DIPERTAHANKAN atas putusan pemilik 29 Nov ~18:08. 0 dari 10 judul memenuhi 4 unsur. Refresh TIDAK mengubah URL (sudah diputuskan: dipertahankan) maupun judul sebelum putusan pemilik (§10) — refresh isi dulu, judul diputuskan terpisah.

**Yang TIDAK masuk pemetaan:** 5 berita + 1 statistik (§3.2) — bukan panduan, tidak di-refresh ke pola Garuda Journey.

## 8. Urutan pengerjaan

Aturan urut: pilar dulu, baru cluster di bawahnya — kecuali pilot Fushimi Inari yang sudah selesai sebelum pilar Kyoto (pilar Kyoto menjadi artikel ke-2). Refresh artikel live dikerjakan di gelombang yang sama dengan pilarnya, supaya struktur tautan internal lengkap sejak awal.

### Gelombang 1 — Fondasi + Kyoto (5 artikel)

1. **Fushimi Inari Taisha** — PILOT, instal sesudah gate draf QC lolos. (Draf + media selesai.)
2. **Kyoto Travel Guide** — pilar P2 BARU. (Memberi rumah bagi pilot.)
3. **Kiyomizu-dera** — cluster P2 BARU. (Atraksi Kyoto #2.)
4. **Japan Travel Guide** — refresh pilar P1 (hub). (Hub yang ditaut semua pilar.)
5. **Tokyo Travel Guide** — pilar P3 BARU. (Keyword kota terbesar.)

### Gelombang 2 — Kota besar (7 artikel)

6. Arashiyama Bamboo Grove (P2) · 7. Senso-ji Temple (P3) · 8. Shibuya Crossing (P3) · 9. Tokyo 3-Day Itinerary (P3) · 10. Osaka Travel Guide (P4 pilar) · 11. Dotonbori (P4) · 12. Osaka Castle (P4).

### Gelombang 3 — Perencanaan (11 artikel)

13. Best Time to Visit Japan (P1) · 14. Japan Packing List (P1) · 15. Japan Itinerary (P5 pilar) · 16. Japan 10-Day Itinerary (P5) · 17. Getting Around Japan (refresh pilar P6) · 18. How to Ride Shinkansen (P6) · 19. Suica vs Pasmo (P6) · 20. Japan Trip Cost (refresh pilar P7) · 21. Japan on a Budget (P7) · 22. Japanese Food (P8 pilar) · 23. Ramen in Japan (P8).

**Sprint sub-cluster (sesudah tiap gelombang, §6):** S1 sesudah G1 — 6 sub-cluster (Fushimi Inari 3, Kiyomizu-dera 3). S2 sesudah G2 — 18 sub-cluster (Arashiyama 3, Senso-ji 3, Shibuya 3, Tokyo 3-Day 3, Dotonbori 3, Osaka Castle 3). S3 sesudah G3 — 27 sub-cluster (Best Time 3, Packing List 3, Japan 10-Day 3, Shinkansen 3, Suica vs Pasmo 3, Japan on a Budget 3, Ramen 3, JR Pass 3, Narita 3). Sub-cluster ditulis sesudah cluster induknya terbit (aturan tautan §9); laju sprint 3–4/minggu (artikel lebih pendek, target 800–1.200 kata). Sub-cluster untuk cluster G4 = backlog (§6), dikerjakan di Gelombang 5 sesudah riset SERP.

### Gelombang 4 — Perluasan (55 artikel)

- **P1:** Japan Etiquette Rules, Where to Stay in Japan.
- **P2:** Gion Kyoto, Kinkaku-ji Kyoto, Nijo Castle, Nishiki Market, Kyoto 3-Day Itinerary, Where to Stay in Kyoto, Nara Day Trip, Uji Day Trip.
- **P3:** Meiji Shrine, Things to Do in Shinjuku, teamLab Borderless, Tokyo 5-Day Itinerary, Where to Stay in Tokyo, Nikko Day Trip, Kamakura Day Trip.
- **P4:** Kuromon Market, Universal Studios Japan, Osaka 2-Day Itinerary, Where to Stay in Osaka, Kobe Day Trip, Himeji Day Trip.
- **P5:** Japan 14-Day Itinerary, Japan 5-Day Itinerary, Japan Cherry Blossom Itinerary (terbit sebelum Maret), Japan Autumn Itinerary (terbit sebelum Oktober).
- **P6:** Haneda Airport to Tokyo, Renting a Car in Japan.
- **P7:** ATM in Japan.
- **P8:** Sushi in Japan, Osaka Street Food, What to Eat in Kyoto, Vegetarian in Japan, Konbini Food in Japan, Japan Izakaya Guide, Matcha in Japan.
- **P9 (pilar + 4 cluster):** Mount Fuji (pilar), Lake Kawaguchiko, Chureito Pagoda, Hakone Day Trip From Tokyo, Climbing Mount Fuji (terbit sebelum Juli — musim pendakian Jul–Sep).
- **P10 (pilar + 5 cluster):** Japan Hidden Gems (pilar), Hiroshima and Miyajima, Hokkaido Travel Guide, Takayama and Shirakawa-go, Kanazawa Travel Guide, Okinawa Travel Guide.
- **Refresh live tersisa:** Japan Visa 2026 (P1), eSIM vs Pocket WiFi (P1), Japan 7-Day Itinerary (P5), JR Pass 2026 (P6), Narita Airport to Tokyo (P6), Cash in Japan (P7), Tax-Free Shopping (P7) — dikerjakan bersama gelombang pilarnya masing-masing (P1/P5/P6/P7), selambat-lambatnya di Gelombang 4.

### Gelombang 5 — Kedalaman lanjutan (sub-cluster backlog)

Sub-cluster untuk 51 cluster Gelombang 4 (backlog §6) — riset SERP + judul dibuat saat gelombang berjalan; laju sprint 3–4/minggu. Di luar hitungan 129 artikel terencana.

**Laju usulan:** 2–3 artikel/minggu untuk pilar/cluster (1 baru + 1 refresh bergantian, mengingat standar mutu: 5 pembanding + sumber primer + media foto nyata per artikel) + 3–4/minggu untuk sprint sub-cluster (artikel lebih pendek, target 800–1.200 kata). Total program 129 artikel ≈ 10–11 bulan (rincian di roadmap). Laju adalah putusan pemilik (§10).

## 9. Aturan tautan internal

1. Setiap cluster menaut ke pilarnya (di In Short + tautan kontekstual pertama).
2. Setiap pilar menaut ke semua cluster-nya + ke hub P1.
3. Hub P1 menaut ke semua pilar.
4. Itinerary menaut ke panduan atraksi/kota yang disebut (contoh: 7-day → Fushimi Inari, Kiyomizu-dera, Senso-ji, Dotonbori, Nara).
5. Panduan kota menaut ke panduan atraksi di kotanya + ke itinerary yang melewatinya.
6. Panduan praktis saling menaut (contoh: JR Pass ↔ Shinkansen Guide ↔ Getting Around; Cash ↔ ATM ↔ Trip Cost).
7. Angka/statistik menaut ke artikel statistik situs dulu (§2.1 butir 8); tautan luar hanya untuk sumber primer fakta (situs resmi, operator).
8. Tidak ada tautan ke artikel yang belum terbit — placeholder diganti teks polos sampai target live (preseden: pilot Fushimi Inari).
9. Setiap sub-cluster menaut ke cluster induknya (di In Short + tautan kontekstual pertama) dan ke pilarnya; setiap cluster menaut ke sub-cluster-nya (di bagian terkait / FAQ).
10. Sub-cluster tidak ditulis sebelum cluster induknya terbit.

## 10. Keputusan yang menunggu pemilik

1. **Judul + slug artikel live (10 artikel):** 10 judul diusulkan berubah — MASIH menunggu putusan pemilik. **Slug: DIPUTUSKAN pemilik 29 Nov ~18:08 ("Pertahankan slug nya") — kelima slug live DIPERTAHANKAN** (japan-trip, japan-visa, how-to-ride-trains-in-japan, jr-pass-worth-it-2026, cash-or-card-in-japan); tidak ada perubahan URL, redirect, atau gate ulang karena slug. Ubah judul saja (tanpa ubah URL) aman. Alasan P1 tetap relevan: sudah di 3 besar pencarian "japan travel guide for beginners".
2. **Laju produksi:** usulan 2–3 artikel/minggu (pilar/cluster) + 3–4/minggu (sprint sub-cluster); ±10–11 bulan untuk 129 artikel. Lebih cepat = risiko mutu turun; lebih lambat = pilar kota terlambat berbulan-bulan.
3. **Skema FAQ:** SoraDigital SEO Optimizer vs JSON-LD tema (terbuka sejak pilot) — harus diputuskan sebelum instalasi pilot.
4. **Kategori per pilar:** usulan 10 kategori di bawah induk Guide (§5) — atau tetap satu kategori Guide.
5. **Berita + statistik:** tetap di luar rencana Guide ini (berita ikut aturan berita; statistik jadi sumber data internal) — atau ada rencana terpisah untuk keduanya.

## 11. Lampiran — verifikasi judul (Python, 29 Nov 2026)

Semua 78 judul rencana dicek: panjang ≤60 karakter, keyword verbatim di judul, mengandung angka, mengandung power word (Proven/Best/Complete/Ultimate/Easy/Fast/Hidden/Must-Try).

- **Putaran 1:** 77/78 lolos. 1 gagal: "Japan Cherry Blossom Itinerary: 7 Proven Days in Sakura Season" (62 karakter).
- **Perbaikan:** diganti "Japan Cherry Blossom Itinerary: 7 Proven Sakura Days" (52 karakter) — diverifikasi ulang.
- **Putaran 2:** **78/78 lolos.** Semua slug turunan keyword valid (huruf kecil + hubung).
- **Putaran 3 (revisi 29 Nov 2026 — aturan ekor keyword):** 11 judul berubah (4 pilar + 7 cluster, §12) dicek: panjang ≤60, keyword baru verbatim, angka, power word, slug = keyword. **11/11 lolos.**
- **Putaran 4 (sub-cluster, 29 Nov 2026):** 51 judul sub-cluster dicek dengan kriteria yang sama + keyword ≥5 kata. Putaran 4a: 49/51 lolos; 2 gagal panjang ("Do You Need Tickets in Advance for Osaka Castle? 5 Proven Tips" 62 kar; "JR Pass Calculator for Tokyo Kyoto Osaka Trip: 3 Proven Steps" 61 kar). Perbaikan: keyword pertama dipangkas ke bentuk kepala ("do you need tickets for osaka castle", frasa riset lengkap dicatat di §6); judul kedua diganti power word ("3 Easy Steps"). Putaran 4b: **51/51 lolos.**

**Sumber yang dipakai rencana ini:**
- Inventaris live: sitemap `https://wowjapan.asia/sseo-sitemap-post-post-1.xml` + arsip `https://wowjapan.asia/category/guide/` (29 Nov 2026).
- Riset fitur: `~/workspace/research_notes/fitur-blog-wisata-referensi-20261128-1920/report.md` (japan-guide.com, Inside Kyoto, Nomadic Matt, The Planet D, Lonely Planet, Tripadvisor, Migrationology, The Blonde Abroad).
- SERP 29 Nov 2026: "japan travel guide for beginners first trip", "kyoto travel guide things to do first time", "tokyo travel guide first time visitors", "japan itinerary 10 days two weeks first trip", "what to eat in japan food guide beginners", "osaka travel guide things to do first time dotonbori", "mount fuji day trip from tokyo hakone guide", "best time to visit japan cherry blossom autumn".
- Acuan kualitas/struktur: draf pilot `~/workspace/wow-japan/draf/fushimi-inari-taisha/draf.md` (2.648 kata) + `catatan-riset.md`.

## 12. Changelog — revisi 29 Nov 2026 (aturan ekor keyword + sub-cluster)

**Aturan baru (pemilik 29 Nov ~05:01):** pilar short-tail (1–3 kata), cluster medium-tail (3–5 kata), sub-cluster long-tail (5+ kata). Ditulis sebagai §2.4.

**Perubahan keyword (11):**

| Artikel | Keyword lama | Keyword baru | Alasan |
|---|---|---|---|
| P1 pilar (LIVE) | `japan trip for beginners` (4 kata) | `japan travel guide` (3) | Short-tail; artikel sudah ranking 3 besar untuk "japan travel guide for beginners"; frasa lama tetap di badan sebagai frasa sekunder; SLUG≠ (`japan-trip` vs `japan-travel-guide`) — putusan pemilik |
| P8 pilar | `what to eat in japan` (5) | `japanese food` (2) | Short-tail; frasa lama tetap di badan sebagai frasa sekunder |
| P9 pilar | `mount fuji day trip from tokyo` (6) | `mount fuji` (2) | Short-tail; frasa lama tetap di badan sebagai frasa sekunder; TIDAK dijadikan sub-cluster (menduplikasi cakupan pilar) |
| P10 pilar | `japan off the beaten path` (5) | `japan hidden gems` (3) | Short-tail; terbukti dari judul SERP ("Hidden Gems of Japan", "Japan's Hidden Gems"). CATATAN: frasa "hidden gem" dilarang di badan artikel untuk satu tempat (panduan gaya §5) — di sini dipakai sebagai keyword kategori yang sudah baku di SERP; badan artikel tetap menamai tiap tempat secara konkret. **DIPUTUSKAN pemilik 29 Nov ~05:27: tetap `japan hidden gems`.** Alternatif `hidden japan` ditolak: Google Trends 29 Nov 2026 — rata-rata 12 bln 49 vs 2 untuk `japan hidden gems`, TAPI melonjak Jul 2025–Jun 2026 (puncak 100, mgg 28 Jun 2026) lalu jatuh tajam ke 9–10 di Nov 2026 (risiko tren sesaat); `japan hidden gems` rendah tapi stabil + SERP terbukti. Bentuk tunggal `japan hidden gem` juga ditolak (rata-rata 1, mgg terakhir 0, tidak cukup data related queries) |
| P1 Visa (LIVE) | `japan visa` (2) | `japan visa requirements` (3) | Medium-tail; terbukti dari judul SERP traveldojo ("Japan Visa Requirements for Tourists"); SLUG≠ (`japan-visa` vs `japan-visa-requirements`) — putusan pemilik |
| P1 Etiquette | `japan etiquette` (2) | `japan etiquette rules` (3) | Medium-tail; bentuk natural yang dicari |
| P6 Shinkansen | `shinkansen guide` (2) | `how to ride shinkansen` (4) | Medium-tail; terbukti dari judul/heading SERP ("How to Ride the Shinkansen", jeepe/anshin-japan) |
| P8 Kyoto Food | `kyoto food` (2) | `what to eat in kyoto` (5) | Medium-tail; terbukti dari judul SERP foodinjapan.org ("What to Eat in Kyoto: 20 Must-Try Foods") |
| P8 Konbini | `konbini food` (2) | `konbini food in japan` (4) | Medium-tail; gabungan dua frasa terbukti ("Konbini Food" bylocaljapan + "Konbini in Japan" japan-atlas) |
| P8 Izakaya | `izakaya guide` (2) | `japan izakaya guide` (3) | Medium-tail; terbukti dari judul SERP japanrealguide ("Japan Izakaya Guide") |
| P2 Kinkaku-ji | `kinkaku-ji` (1, proper noun) | `kinkaku-ji kyoto` (2) | Perpanjangan natural yang terbukti dari judul SERP esimjapan ("Kinkaku-ji Kyoto Travel Guide"); "Golden Pavilion" tetap di badan sebagai frasa kedua |

**Proper noun yang diperiksa dan TETAP nama telanjang** (SERP memakai nama telanjang sebagai bentuk dominan): `kiyomizu-dera` (judul SERP: "Kiyomizu-dera" / "Kiyomizu-dera Temple, Kyoto" — frasa "kiyomizu-dera kyoto" tidak terbukti), `nijo castle`, `nishiki market`, `fushimi inari taisha` (pilot — sudah masuk gate, tidak disentuh), `gion kyoto`, `senso-ji temple`, `shibuya crossing`, `meiji shrine`, `teamlab borderless`, `dotonbori`, `osaka castle`, `kuromon market`, `jr pass`, `lake kawaguchiko`, `chureito pagoda`.

**Perbaikan data:** md5 draf pilot Fushimi Inari diperbarui `815e247d...` → `dc9a33f5c879740bbde21bda53e8a04c` (verifikasi dari berkas di disk 29 Nov 2026); status gate: diminta, menunggu verdict.

**Sub-cluster ditambahkan (§6):** 51 artikel long-tail dari riset SERP 29 Nov 2026 (22 query, laporan riset `/tmp/riset-subcluster-wow-japan.md`); 17 cluster induk (Gelombang 1–3 + JR Pass + Narita); produksi di sprint S1–S3 (§8). Backlog: sub-cluster untuk 51 cluster G4 — riset saat gelombang berjalan (Gelombang 5).

**Dampak hitungan:** SLUG≠ artikel live 4 → 5 (tambah: visa); total program 78 → 129 artikel; estimasi 7–9 bulan → 10–11 bulan.

**Keputusan pemilik 29 Nov ~05:27 (Google Trends):** P10 tetap `japan hidden gems` (alasan di baris P10 di atas). Kandidat sub-cluster dari Trends: `hidden gems in tokyo` (related query teratas untuk `japan hidden gems`, 12 bln) — masuk backlog Gelombang 5.
