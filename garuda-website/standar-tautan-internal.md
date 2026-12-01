# Standar Tautan Internal Blog Garuda Website — Strategi Link Sculpting

Tanggal: 25 November 2026.
Dasar: artikel "Apa Itu Link Sculpting: Cara Kerja + 3 Fakta Terbaru" (live) + audit tautan internal 25 Nov 2026 (`~/workspace/tmp-verif/audit-tautan-internal-link-sculpting.md`).

## Prinsip (dari artikel Link Sculpting)

1. **Nofollow internal sudah mati sebagai alat pemahat** sejak 2008 (dijelaskan Cutts Juni 2009: tautan nofollow tetap dihitung sebagai pembagi, bagiannya menguap). Sejak Sep 2019 nofollow/sponsored/ugc hanya petunjuk; sejak 1 Mar 2020 juga untuk crawling/indexing.
2. **Penggantinya adalah arsitektur tautan internal:** halaman penting ditaut dari beranda, halaman kategori, dan artikel panduan. Satu tautan beranda lebih kuat dari puluhan nofollow.
3. **Cek laporan tautan Search Console SEBELUM mengubah apa pun.**
4. **Nofollow internal hanya untuk** halaman keranjang/login/cetak/pratinjau/RSS. Halaman yang tidak boleh terindeks: bisa dirayapi + noindex (bukan nofollow, bukan robots.txt disallow).
5. Breadcrumbs menunjukkan hierarki.

## Aturan baku blog Garuda

0. **Landing page adalah target tautan #1.** Halaman layanan (landing page) mendapat tautan dari halaman relevan yang memiliki otoritas tinggi — definisi kuat, pilar, panduan — bukan dari artikel mana pun. Artikel berotoritas yang relevan wajib menaut ke landing page layanannya yang sesuai (nama layanan atau frasa deskriptif sebagai jangkar, di tempat pembaca memang membutuhkan layanan itu — CTA akhir / bagian yang relevan — bukan dipaksa ke semua artikel). Satu tautan landing per artikel sumber per target; jangan menumpuk.
1. **Artikel baru dilarang terbit tanpa pipa keluar maupun pipa masuk dari klasternya.** Tiap artikel yang disentuh (refresh maupun perbaikan) wajib menambah minimal 1 tautan keluar ke pilar/statistik/layanan yang relevan.
2. **Artikel statistik adalah pusat data.** Setiap angka di artikel menaut ke artikel statistik yang relevan bila ada (bila tidak ada angka itu di statistik, taut ke sumber primer).
3. **ILJ (Internal Link Juicer):** biarkan menaut kata glosarium umum secara otomatis pada kemunculan pertama. JANGAN menaut manual ke artikel glosarium/tool-review — tulis kata kuncinya secara alami dan biarkan plugin menautnya. Tautan manual hanya untuk: blok "Artikel terkait:"/"Baca:", sumber eksternal, CTA akhir, dan target prioritas (statistik, linkable, layanan).
4. **Target prioritas (hampir tidak mendapat pipa otomatis — hanya bisa dialiri manual):** seluruh artikel statistik 2026, Template Audit SEO (satu-satunya linkable), definisi "Apa Itu Jasa SEO", "Apa Itu Link Sculpting", "Orphan Pages dalam SEO".
5. **0 nofollow internal — dipertahankan.** Bila ada halaman yang tidak boleh terindeks, pakai noindex/robots.txt sesuai artikel Link Sculpting. Jangan pernah memakai nofollow sebagai alat pemahat.
6. **Satu URL kanonis per artikel.** Sebelum menaut, periksa tidak ada duplikat slug (root vs `/blog/`). Duplikat yang ketahuan: pilar Link Building punya dua URL (`/metode-link-building` root + `/blog/metode-link-building/`) — lihat rencana eksekusi butir 1.
7. **Beranda root:** menaut ke tiap pilar blog (ruang lingkup chat utama — beranda root bukan ruang lingkup chat blog).
8. **Verifikasi sesudah menambah tautan:** periksa dari halaman depan (untuk tautan ILJ) + REST segar (untuk tautan manual); audit ulang sesudah tiap batch eksekusi.

## Data dasar audit 25 Nov 2026

- 1.491 halaman diaudit (1.481 post + 11 halaman, sapuan REST 24–25 Nov 2026). 37.806 tag `<a>`; 26.069 internal; 11.737 eksternal/lain.
- **224 halaman yatim (0 tautan masuk, 15%)** — 98 di antaranya terbitan 2025 (klaster bulk tanpa pipa tautan masuk). 802 halaman (54%) hanya punya 1–4 tautan masuk.
- **Nofollow internal: 0** — tidak satu pun tautan internal di isi memakai `rel` nofollow/sponsored/ugc.
- 10 target teratas (definisi umum: SEO, website, platform, iklan, media sosial, keyword) menyedot hampir semua pipa otomatis ILJ (anchor kata yang sama, 1× per artikel sumber).
- Artikel statistik 2026 kering: Statistik SEO 2026 10 tautan masuk, Statistik Link Building 9, Statistik Digital Marketing 8, Statistik E-Commerce 6, Data Pengguna AI 6 (4 sumber), Harga Backlink 4, Pencarian Suara 3, Biaya Iklan 3 (hanya dari halaman depan blog), Studi 518 Artikel 3 (hanya dari halaman depan blog).
- Duplikat pilar: `/blog/metode-link-building/` 237 tautan (147 sumber) vs `/metode-link-building` root 15 tautan (11 sumber) — 252 pipa terbelah dua untuk satu artikel yang sama.
- Beranda root hanya menaut 9 layanan, 0 artikel blog (dari ekstraksi teks; navigasi header/footer tidak tertangkap penuh). **Terverifikasi induk via curl 25 Nov ~06:10 (HTML beranda 124.550 byte): 77 href, hanya 2 ke /blog/ — keduanya ke alamat polos `https://www.garuda.website/blog/`, 1 di antaranya di `<nav>` — dan 0 ke artikel, pilar, maupun statistik mana pun.** Satu-satunya pipa beranda → blog adalah tautan menu ke beranda blog.
- **6 dari 12 artikel terkuat blog tidak menaut ke landing page mana pun** — termasuk artikel terkuat "Apa Itu Website" (1.070 tautan masuk) dan "Konten Berkualitas Tinggi" (425).
