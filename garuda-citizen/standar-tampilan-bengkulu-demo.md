# Standar Tampilan Garuda Citizen Bengkulu — Demo tagDiv Newspaper

Referensi: https://demo.tagdiv.com/newspaper/ (demo tagDiv Newspaper).
Keputusan pemilik situs (15 Nov 2026 06:08): "Tanpa merubah struktur demo yang ada ya.. hanya isi dengan konten kita" — struktur, posisi, dan ukuran mengikuti demo; yang diganti hanya isi/konten.
Diukur: 15 Nov 2026 17:14–17:19 WIB (desktop) dan 18:03 WIB (HP 360 px). Diperbarui 18:55 WIB.

## 1. Kontainer konten (padding kiri-kanan)
- Lebar konten: 1068 px (tetap).
- Margin kiri-kanan: simetris — 418/418 px pada viewport 1904; 186/186 px pada viewport 1440.
- Toleransi: 0 px (sama persis dengan demo).
- Status live 15 Nov 17:19: SAMA (0 px). Menu pertama dan ticker juga sama (lihat §2).
- Padding kanan: sedang diukur room Bengkulu (beranda + single post, desktop + HP 360 px) sejak 18:40 — hasil belum masuk.

## 2. Menu & ticker
- Item menu pertama: x = tepi kiri kontainer + 15 px (433 pada 1904; 201 pada 1440).
- Ikon pencarian kanan sejajar tepi kanan kontainer.
- Label ticker: x = tepi kiri kontainer + 18 px (436 pada 1904).
- Status live: SAMA.

## 3. Logo header
- Ukuran: 243×60 px.
- Offset kiri: +50 px dari tepi kiri kontainer (x 468 pada 1904; x 236 pada 1440).
- Celah logo → banner: 48 px (demo).
- Logo harus center vertikal di bilah header (acuan demo).
- Status live: SUDAH SAMA (diperbaiki 17:52, terverifikasi live) — logo desktop 243 px, offset +50 px tepat.
- Catatan: logo saat ini berupa gambar; teks logo "Garuda Citizen" 48px/24px disembunyikan (display:none).
- Logo header root (garudacitizen.com): teks "Garuda Citizen" kuning tanpa ikon, center 0,5 px di desktop dan HP — selesai 18:07, tanpa CSS.
- Celah logo → banner live 27 px (bukan 48 px demo) — DITERIMA pemilik situs 17:53 ("Cukup"); banner tidak digeser. (Lihat §4.)

## 4. Banner header (desktop)
- Ukuran demo: 728×90 px (leaderboard standar).
- Tepi kiri: x = tepi kiri kontainer + 340 px (758 pada 1904; 526 pada 1440).
- Status live: ukuran banner 748×68 px (file kita 980×90; rasio 11,0 vs 8,1 demo) — DITAHAN: memaksa ke 728×90 akan menggepengkan banner; perlu versi gambar 728×90 atau keputusan pemilik situs. Celah ke logo 27 px — DITERIMA (17:53).

## 5. Footer
- Bar bawah: copyright tepi kiri = tepi kontainer (±1 px); tautan tepi kanan = tepi kontainer (±1 px).
- Kolom atas (pada 1904): "EDITOR PICKS" x 419 (= tepi kontainer +1 px); "ABOUT US" x 697; "POPULAR CATEGORY" x 1163.
- Status live: SUDAH SAMA (diperbaiki 17:52, terverifikasi live) — "Pilihan Redaksi" −21 px, "Tentang Garuda Citizen" −10 px, logo footer −7 px, "FOLLOW US" +7 px. Catatan: margin desktop sempat membuat "Pilihan Redaksi" terpotong di pratinjau HP, di-set 0 khusus HP; tidak ada luapan.

## 6. Luapan horizontal
- Tidak ada (scrollWidth = innerWidth) pada desktop.
- Status live: tidak ada luapan pada desktop. HP: padding kanan sedang diukur (lihat §1).

## 7. HP 360 px (terukur sebagian, 18:03)
- Hamburger: home 39 px, single page 39 px, judul 38 px dari tepi layar (selisih 1 px, sejajar) — dilaporkan room 18:03. DISKREPANSI: QC mengukur hamburger 23,5 px dan judul 40,5 px di tangkapan HP 19:49 — perlu ukur ulang live sebelum angka ini dipakai sebagai acuan. (24 px adalah angka pratinjau template terisolasi.)
- Latar menu mobile: gambar Tabot — file `tabot-menu-bg-user-540-q75.webp` (koreksi pemilik situs 20:02: "Kan kemarin gambar Tabot"). BUKAN foto demo `mobile-bg.jpg` (foto wanita tagDiv, 380×600) — sempat jadi latar sejak 17:25; terverifikasi QC sudah hilang dari kode live 21:00. Jangan polos gelap.
- Akar masalah hamburger (KOREKSI atas dugaan QC 17:27): BUKAN header single page terpisah — melainkan blok Mobile menu di zona "MOBILE MENU STICKY" yang masih margin lama (−13); sudah disamakan ke 3.
- Logo sticky: harus logo Garuda Citizen (ikon merah + teks putih), bukan demo "NEWS12PAPER" — terverifikasi live 18:33.
- Retina logo desktop: file teks hitam (diperbaiki 18:37).
- Kriteria tersisa: logo tidak terpotong dan tidak menabrak hamburger/pencarian; tidak ada luapan horizontal.

## 8. Catatan lain (bukan CSS)
- Teks di dalam gambar berita terpotong di tepi gambarnya sendiri (headline hero, thumbnail, gambar "Audit BPK") — masalah gambar sumber yang ter-crop, bukan layout. Perlu gambar sumber baru.

## Pemantauan
- QC memeriksa berkala (cron 2 jam sekali, 07:00–21:00 WIB; run pertama 15 Nov 19:21 WIB) dan melaporkan bila ada nilai yang menyimpang dari standar ini.
- Nilai yang sudah DITERIMA pemilik situs (celah banner 27 px) tidak dilaporkan sebagai penyimpangan.
- Standar ini yang berlaku; perubahan ukuran/logo/banner harus disetujui pemilik situs dulu.
