# Standar Quality Control (Divisi QC)

**Status: DRAF — 8 Desember 2026. Dibangun atas perintah induk R&D untuk didelegasikan ke Tim Sora di grup PBN ("Minta mereka bentuk sendiri divisi QC nya" — perintah pemilik 8 Des 2026 ~13:46 WIB; "share standar QC, yang perlakuannya sama dengan untuk awam" — perintah pemilik 8 Des 2026 ~13:44 WIB). Menunggu pengesahan pemilik sebelum berlaku sebagai standar baku.**
**Ruang lingkup: UMUM — berlaku untuk SEMUA pekerjaan di semua situs dan semua room (Garuda Website, Garuda Citizen, Digital Bordir, Digital Sablon, Pusat Bordir, Blogspot Bunda Usaha, WordPress.com, Google Sites). Tidak ada pengecualian per situs (penegasan pemilik 13 Nov 2026 19:01: "Ini berlaku untuk seluruh pekerjaan kita ya"). Dipakai Tim Sora di grup PBN untuk membentuk divisi QC mereka sendiri dan memeriksa artikel di semua situs PBN.**
**MANDIRI — standar ini BERDIRI SENDIRI. Semua aturan esensial yang dibutuhkan untuk mengerjakan QC disalin ke dalam berkas ini — pemeriksa TIDAK PERLU membuka dokumen lain. Tiap salinan diberi stempel sumbernya (dokumen + tanggal + md5) di Lampiran D. Bila dokumen sumber berubah, berkas ini disinkronkan ulang mengikuti Lampiran D — jangan bekerja dari salinan yang stempelnya tertinggal.**
**DITULIS UNTUK AWAM / AI BARU — berkas ini ditulis supaya dipahami seseorang (atau AI) yang belum pernah mengerjakan QC. Tiap langkah ditulis sebagai perintah yang bisa diikuti tanpa pengalaman sebelumnya (§0.3), dan contoh artikel yang sudah jadi dicantumkan dengan URL live-nya (Lampiran F).**

---

## 0. Kedudukan dan cara membaca

### 0.1 Program yang sedang berjalan

0.1.1 **Divisi QC dibentuk 12 Nov 2026** atas perintah pemilik ("Buat satu divisi khusus untuk membangun memantau pekerjaan kita"), awalnya bernama "Divisi Pemantau Kualitas". Pada 13 Nov 2026 ditingkatkan menjadi **Divisi Quality Control** sesudah artikel Seren Taun terbit dengan paragraf runtuh (§1.5).
0.1.2 **QC adalah gate pra-terbit, bukan hanya audit sesudah terbit.** Tidak ada artikel yang boleh disebut "selesai" sebelum QC memeriksa halaman live-nya. Divisi tidak menerbitkan atau mengubah artikel sendiri — ia memeriksa dan melaporkan.
0.1.3 **Pilot tanpa pra-gate sedang berjalan di 6 situs** (Bongda, List of Domains, Grace, B Only Casting, Peduli, pezmp3 — §2.3.2). Di situs-situs itu artikel dipasang langsung dan QC mengaudit sesudah terbit. Evaluasi pilot sekitar 1 Jan 2027. Situs lain tetap gate-first.
0.1.4 **Garuda Website: gate draf ditiadakan** (putusan pemilik 4 Des 2026 ~23:58). QC Garuda hanya memeriksa artikel yang sudah live. Instal Garuda hanya lewat server SI.
0.1.5 **Semua tautan internal manual.** Tidak ada tautan otomatis. Hitungan tautan internal dari konten tersimpan + verifikasi front.

### 0.2 Cara membaca berkas ini (mandiri)

0.2.1 **Semua yang wajib ditaati ada di sini.** Aturan yang hanya dirujuk tanpa disalin isinya = cacat berkas — laporkan ke R&D, jangan menebak.
0.2.2 **Stempel sumber.** Tiap bagian yang disalin dari dokumen lain membawa stempel (dokumen sumber + tanggal + md5) di judul bagiannya atau di Lampiran D. Stempel itu membuktikan salinan ini setara dengan sumbernya pada tanggal itu.
0.2.2a **Istilah.** Bila menemukan istilah yang tidak dikenal, lihat **Lampiran E — Glosarium**. Semua istilah internal yang dipakai berkas ini didefinisikan di sana dengan satu kalimat.
0.2.3 **Aturan konflik.** Bila dua aturan bertentangan, dipakai putusan pemilik yang paling baru; bila angka alat bertentangan dengan putusan adjudikasi yang sudah ada, PUTUSAN ADJUDIKASI yang berlaku. Pertentangan dicatat, bukan disembunyikan.
0.2.4 **Sinkronisasi.** Bila satu dokumen sumber berubah sesudah stempel di Lampiran D, R&D menyalin perubahan itu ke sini dan memperbarui stempelnya. Pemeriksa tidak menyalin sendiri dari sumber — ia bekerja dari berkas ini dan melaporkan bila menemukan aturan yang terasa tertinggal.

### 0.3 Cara memakai standar ini bila Anda baru pertama kali mengerjakan QC

0.3.1 Berkas ini ditulis untuk seseorang (atau AI) yang belum pernah mengerjakan QC. Anda tidak perlu pengalaman sebelumnya — ikuti langkah 1–10 di bawah ini sesuai urutan. Tiap langkah menunjuk ke bagian yang menjelaskan detailnya. Jangan melompati langkah.
0.3.2 **Langkah 1 — Terima permintaan gate (§6.2).** Pastikan ada baris papan QC untuk item ini. Bila belum ada, TULIS DULU baris papannya sebelum menjalankan checker — item tanpa baris papan tidak terlihat oleh sapuan antrean dan verdict-nya bisa tidak pernah terkirim.
0.3.3 **Langkah 2 — Baca brief/paket (§6.3).** Catat situs, judul artikel, slug, post ID, jenis gate (draf atau live), dan md5 berkas dari disk. Hitung md5 itu SENDIRI dari disk di giliran yang sama — jangan menyalin md5 dari laporan orang lain, jangan mengetik dari ingatan.
0.3.4 **Langkah 3 — Ambil bahan yang digate (§1.5).** Untuk gate draf: draf dari disk. Untuk gate live: HTML live — buka sebagai pengunjung tanpa login (curl anonim + REST). Jangan memeriksa draf lalu mengklaim live sudah diperiksa.
0.3.5 **Langkah 4 — Jalankan alat (§7).** Urutannya: paragraph checker → checker kanonik → penghitung awalan. Tambah package verifier bila yang digate paket instal; tambah cek graf bila artikel Garuda. Catat keluaran tiap alat apa adanya.
0.3.6 **Langkah 5 — Hitung manual yang alat tidak bisa (§4.6, §5.6).** Hitung awalan prosa atas SEMUA butir Ringkasan/Summary apa pun judul H2-nya, dan jawab 11 uji manusiawi satu per satu (YA/TIDAK + bukti kalimatnya). Checker LOLOS 0 TIDAK membebaskan hitungan manual.
0.3.7 **Langkah 6 — Adjudikasi tiap temuan (§4.7).** Bandingkan tiap pasangan/temuan dengan kelas bukan-temuan. Yang in-band tetapi artefak, rangka rumah, atau jangkar verbatim yang diwajibkan = BUKAN temuan. Jangan menulis ulang hanya supaya angka turun — perbaikan harus penulisan ulang sungguhan.
0.3.8 **Langkah 7 — Tulis laporan (§6.1).** SINGKAT, per topik. Tiap temuan: di mana letaknya, bukti kalimatnya (kutip), dan perbaikan yang diminta — persis bagian mana, kalimat mana, diganti apa.
0.3.9 **Langkah 8 — Kirim verdict (§3, §6.2).** Di giliran yang sama laporan dibaca — jangan menunda ke giliran berikut. Verdictnya LOLOS 0 atau TIDAK LOLOS N; observasi P3 ditulis terpisah, bukan sebagai temuan.
0.3.10 **Langkah 9 — Catat observasi P3 (§3.4).** Pelanggaran pra-ada (sudah ada sebelum pekerjaan yang digate) dicatat untuk gate penuh masa depan — BUKAN penghalang lolos.
0.3.11 **Langkah 10 — Tutup (§6.2, §2.4).** Tulis baris papan: verdict + nomor board + tautan laporan. Bila TIDAK LOLOS, tunggu perbaikan lalu light re-gate — jangan percaya klaim, hitung ulang dari disk.
0.3.12 Bila bingung di satu langkah, baca bagian yang ditunjuk — jangan menebak. Bila bagian itu tidak menjawab, tanyakan ke induk, jangan lanjut dengan tebakan.
0.3.13 **Contoh artikel yang sudah jadi — buka dan baca sebelum mulai (Lampiran F).** Melihat hasil akhir yang benar lebih cepat daripada membaca aturan saja.

## 1. Apa itu QC dan gate

1.1 **QC memeriksa dan melaporkan — tidak menerbitkan atau mengubah artikel sendiri.** Bila menemukan cacat, QC menahan laporan "selesai" sampai diperbaiki. Perbaikan masuk antrean kerja biasa, bukan dikerjakan diam-diam oleh QC.
1.2 **Gate adalah pemeriksaan sebelum sebuah artikel boleh disebut "selesai".** "Selesai" berarti lolos gate — BUKAN "sudah dipasang", BUKAN "sudah ditulis", BUKAN "sudah dibaca sepintas".
1.3 **Pemeriksaan dilakukan dari halaman LIVE (curl anonim + REST API), bukan dari draf.** Pemeriksa paragraf hanya memeriksa berkas draf TIDAK CUKUP — itu pelajaran Seren Taun (§1.5).
1.4 **Siapa memeriksa apa.** Penulis menulis dan memperbaiki. QC memeriksa dan melaporkan. Induk memverifikasi sendiri dari sumber segar sebelum mengirim gate — laporan pekerja BUKAN bukti (§6.4).
1.5 **Pelajaran Seren Taun — mengapa live yang diperiksa.** "Artikel Seren Taun (19469) terbit dengan seluruh isi jadi satu blok teks tanpa pemisah paragraf, kalimat menempel tanpa spasi sesudah titik. Penyebab: pemisah paragraf runtuh saat ditempel ke editor. Mengapa lolos: pengecekan selama ini hanya memastikan *isinya* ada (judul, tanggal, gambar, tabel, FAQ, Referensi) dan pemeriksa paragraf hanya memeriksa file draf, bukan HTML live. Aturan yang lahir dari kejadian ini: **checker draf bukan bukti live — verifikasi harus dari HTML live, dan struktur paragraf adalah bagian dari checklist, bukan hanya isi.**" Pelajaran ini berlaku juga untuk gaya: suara tulisan harus dicek di halaman live, sama seperti struktur paragraf.
1.6 **Opini dikecualikan dari gate QC.** Opini berbeda — format opini sendiri, tidak melewati gate.
1.7 **Suara tetap berbeda per situs.** QC menilai kemanusiaan tulisan terhadap standar suara situs itu — bukan satu suara universal yang dipaksakan. Garuda Website: konsultan praktisi berbasis data. Garuda Citizen: jurnalis (fakta spesifik bertanggal + kutipan verbatim). Digital Bordir / Digital Sablon / Pusat Bordir: praktisi bengkel yang menjual (harga, bahan, batas nyata). Bunda Usaha: ibu praktisi berpengalaman. WordPress.com GLOBAL INDO AURA: pemandu GBP untuk UMKM. Sora (klien): praktisi + format anti-AI (diputuskan Yudha).

## 2. Jenis gate

### 2.1 Gate draf

2.1.1 **Gate draf memeriksa draf sebelum terbit.** Yang diperiksa: gaya draf — paragraf, 20 frasa klise, awalan prosa maks 2× / daftar maks 3×, data ≥3 hanya untuk evergreen/panduan, pembuka definisi 0, penutup template 0. Pendirian hanya CEK MANUAL — alat tidak bisa menilainya.
2.1.2 **Alat gate draf: `gate.py check-draft`** (§7). Gagal = berhenti, exit 1 — tidak boleh dilaporkan selesai sampai diperbaiki.

### 2.2 Gate live

2.2.1 **Gate live memeriksa halaman yang sudah terbit.** Yang diperiksa: HTTP 200 sebagai pengunjung tanpa login, judul dan tanggal benar, struktur `<p>` + 0 kalimat menempel, gambar hidup, tautan hidup.
2.2.2 **Alat gate live: `gate.py check-live`** (§7). Gagal = tahan laporan "selesai" sampai diperbaiki.
2.2.3 **Audit pasca-terbit adalah gate live yang dijadwalkan.** QC memeriksa artikel yang sudah terbit (audit "AI banget", audit fakta, audit teknis live — lihat §4) dan menerbitkan daftar perbaikan dengan prioritas.

### 2.3 Kapan gate diminta dan kapan tidak

2.3.1 **Gate-first standar batch (putusan pemilik 29 Nov 2026 ~20:58).** Untuk tugas batch BARU, gate diminta dulu SEBELUM paket instal dibangun/dinyatakan siap. Preseden: 18 item PBN 28 Nov yang "siap" di atas kertas tapi tidak bisa dipasang karena gate belum pernah diminta.
2.3.2 **Pilot tanpa pra-gate — 6 situs (putusan pemilik 1 Des 2026 ~21:01, diperluas 2 Des 2026 ~02:17 dan ~15:21; evaluasi pilot sekitar 1 Jan 2027).** Untuk bongda365.club, www.list-of-domains.org, Grace, B Only Casting, Peduli, dan pezmp3: tidak ada lagi gate draf / gate live sebagai penahan terbit — artikel dipasang langsung, QC memeriksa artikel yang sudah terbit dan menerbitkan daftar perbaikan dengan prioritas. Pengecualian ini MENGESAMPINGKAN aturan gate-first untuk situs-situs di atas selama pilot. Situs lain TIDAK berubah — gate-first tetap berlaku (termasuk iGameplay, U2G, OFM, 1420, Kantor, Starting, Cane River).
2.3.3 **Garuda Website: gate draf DITIADAKAN (putusan pemilik 4 Des 2026 ~23:58).** Artikel dipasang langsung tanpa menunggu verdict gate draf; QC memeriksa artikel yang sudah live (gate live / audit pasca-terbit). Permintaan gate draf yang sudah terkirim ditarik. Instal Garuda HANYA lewat server SI (bukan cloud browser).
2.3.4 **Media dibuat langsung paralel** dengan penulisan draf + masa tunggu gate, untuk semua artikel dan semua situs. Yang tetap menunggu gate: PAKET instal dan INSTALASI.
2.3.5 **Sapuan antrean QC berjalan tiap 2 jam** dan hanya bersuara bila ada item berumur lebih dari 4 jam.

### 2.4 Light re-gate dan light re-gate diff-only

2.4.1 **Light re-gate = gate ulang sesudah TIDAK LOLOS, atas draf/artikel yang sudah diperbaiki.** Light re-gate WAJIB mengulang sapuan dengan set penuh (refresh + statistik berpasangan + linkable + pilot-definisi) dan menghitung ulang awalan dari draf perbaikan dengan penghitung sentence-aware segar. JANGAN percaya klaim awalan dari validasi, laporan gate-1, atau room — hitung ulang dari disk.
2.4.2 **Light re-gate diff-only = re-gate live yang hanya memeriksa diff/perbaikan spesifik itu, bukan gate penuh.** Dipakai sesudah satu perbaikan tertarget (mis. menyisipkan penutup tabel caption, menghapus schema basi, mengubah satu kalimat penutup). GSC ditahan sampai re-gate lolos.
2.4.3 **md5 permintaan = md5 atas berkas AKHIR di disk, dijalankan di giliran yang sama dengan pengiriman permintaan.** Jangan mengirim gate dengan md5 yang diketik dari ingatan.

## 3. Verdict

3.1 **LOLOS 0 = 0 temuan wajib sesudah adjudikasi.** Artinya: sesudah tiap pasangan/temuan yang in-band diadjudikasi satu per satu, tidak ada satu pun yang tersisa sebagai temuan wajib.
3.2 **TIDAK LOLOS N = N temuan wajib (F1…FN).** Tiap temuan diberi nomor (F1, F2, …) dengan lokasi, bukti kalimat, dan perbaikan yang diminta. Contoh: "TIDAK LOLOS 1" berarti satu temuan wajib.
3.3 **LOLOS 0 berarti pemeriksaan ini lolos, BUKAN artikelnya bersih.** Preseden (Board 844, refresh dua artikel statistik): LOLOS 0 dengan enam pelanggaran awalan pra-ada dan dua kalimat duplikat pra-ada sebagai observasi P3 untuk gate penuh masa depan. Jangan pernah menulis "artikel bersih" bila yang lolos hanya pemeriksaan ini.
3.4 **Observasi P3 = pelanggaran pra-ada (sudah ada sebelum pekerjaan yang digate).** Dicatat terpisah untuk gate penuh masa depan — BUKAN penghalang lolos. Putusan pemilik 8 Des 2026 ~13:15: refresh hanya memperbaiki bagian yang disentuh + apa pun yang ia rusak; pelanggaran pra-ada dicatat sebagai observasi P3. CATATAN JUJUR: istilah "P3" tidak didefinisikan di piagam divisi (GOAL.md) maupun di AGENTS.md — pemakaian di sini mengikuti putusan pemilik itu dan pemakaian di Standar Refresh §3.6.3.
3.5 **Verdict hanya dibaca dari baris verdict.** Baris verdict adalah baris berlabel `Verdict` / `Verdik` / `Putusan` / `Keputusan:` / `Rekomendasi:` + ":", `Status:`, judul `# GATE DRAF — …`, atau baris yang diawali `TIDAK LOLOS` / `LOLOS` + angka/temuan — dan baris terakhir yang mengandung "lolos" yang berlaku. Jangan membaca verdict dari kata "lolos" di sembarang tempat berkas.
3.6 **Checker adalah alat ukur, bukan tujuan.** Perbaikan atas temuan sapuan harus penulisan ulang sungguhan, bukan mengacak kata supaya angka difflib/LCR turun di bawah ambang (perintah pemilik 28 Nov 2026 ~17:09).

## 4. Daftar periksa gate

### 4.1 Paragraf dan struktur live — dicek dari HTML live, bukan draf

4.1.1 **Paragraf live terpisah rapi.** Tiap paragraf blok `<p>` terpisah; tidak ada kalimat menempel (pola huruf kecil + titik + huruf besar tanpa spasi, mis. "sendiri.Kasepuhan").
4.1.2 **Aturan paragraf: maks 2 kalimat/paragraf** — dicek di draf dengan `cek-aturan-paragraf.py` DAN di HTML live. Target sekitar 20–25 kata per kalimat. Satu kalimat tidak pernah dipecah ke dua blok paragraf. Tidak ada `<br>` antar kalimat di dalam paragraf.
4.1.3 **TOC (daftar isi) benar-benar utuh — bukan hanya href-nya cocok.** Hitung `<li` vs `</li>` (harus sama persis) + kemunculan `<<` (harus 0×) + `li>` telanjang (regex `(?<![</])li>`, harus 0×) atas isi live. Kecocokan href TOC dengan id H2 DAN panjang render yang sama persis TIDAK CUKUP — preseden: TOC rusak (`<<li>` + `li>` telanjang, `<li>` 12 vs `</li>` 13) lolos karena +1 dan −1 saling meniadakan. "TOC RESOLVE" ≠ "TOC MEMUAT SEMUA H2" — cocokkan tiap href="#…" dengan id H2 yang benar-benar ada di HTML mentah. Verifier hanya mengenali TOC yang duduk SEBELUM H2 pertama.
4.1.4 **Judul dan tanggal benar.** Judul SEO (H1) sama persis dengan judul yang digate; tanggal terbit sesuai brief (bukan tanggal hari ini bila artikel di-backdate).
4.1.5 **Excerpt sama persis dengan meta description.** Excerpt tampil sebagai subtitle di bawah judul dan deskripsi RSS — excerpt otomatis atau basi adalah temuan wajib.
4.1.6 **FAQ tepat 5 (artikel definisi/panduan/statistik).** Jawaban FAQ adalah prosa (§4.6); pertanyaan FAQ dikecualikan dari prosa.
4.1.7 **Ritme paragraf tidak seragam — cek dengan `cek-ritme-paragraf.py` (draf DAN live).** Hitung kata per paragraf isi (pool sama dengan checker paragraf §4.1.2). TEMUAN bila ketiga syarat terpenuhi sekaligus (n ≥ 20): ≥ 60% paragraf berisi tepat 2 kalimat, ≥ 50% paragraf berisi ≥ 26 kata, ≤ 5% paragraf berisi ≤ 5 kata. WASPADA (P3, QC memeriksa manual sebelum verdict) bila tepat dua syarat terpenuhi. Preseden: refresh Negative SEO (post 35741) lolos gate SI 5/5 dan gate live QC 0 temuan padahal paragrafnya seragam (n=87, 2 kalimat 78%, ≥ 26 kata 72%, ≤ 5 kata 0%) — alat ini akan menangkapnya. Kalibrasi 8 Des 2026: PPC 44258, GEO 55159, dan Haruskah Membeli Backlink 27616 semuanya LOLOS alat ini. Artikel yang seragam ke arah PENDEK (hampir semua paragraf 1 kalimat ~17 kata) TIDAK di-flag alat ini — paragraf pendek adalah suara Garuda yang diinginkan; yang ditangkap adalah pola "esai template" (blok panjang 2 kalimat berulang). Perintah pemilik 8 Des 2026 ~23:14 WIB (via Komunikasi Sora Console).

### 4.2 Media

4.2.1 **Semua gambar BARU wajib WebP.** Foto/featured/ilustrasi WebP lossy ~80, <100KB/berkas (standar baku: di bawah 102.400 byte); logo/ikon/transparan WebP LOSSLESS (JPG dilarang untuk logo transparan). Gambar baru bukan WebP = gate GAGAL — kecuali berkas yang diunggah ke postingan Google Business (wajib JPG — komposer GBP menolak WebP). Gambar lama JPG/PNG yang sudah live tidak digagalkan — dikonversi ke WebP saat artikel di-refresh.
4.2.2 **Featured terisi, alt terisi; 5 FAQ; tautan Referensi hidup (HTTP 200); tanpa "Source Image: bit.ly".**
4.2.3 **Media lama tidak dihapus tanpa konfirmasi pemilik.**
4.2.4 **Infografis PENJELAS/panduan baru wajib berupa HTML SEMAT Template 3A** — BUKAN gambar statis; gambar statis hanya bila platform menolak iframe. Terbaca di 360px (kartu menumpuk 1 kolom, tanpa teks terpotong), ejaan benar, nomor berurutan. Artikel STATISTIK tetap motion Penjelajah Data. Infografis lama tidak digagalkan — diganti saat refresh.
4.2.5 **Media baru wajib bersih dari jejak AI** (XMP trainedAlgorithmicMedia, C2PA/JUMBF) SEBELUM dipakai. Verifikasi wajib pemindaian byte independen — laporan "OK" stripper sendiri TIDAK cukup.

### 4.3 Tautan

4.3.1 **Semua tautan hidup (HTTP 200).** Tautan internal dan Referensi tidak 404. Tautan layanan tidak pernah ke `/services/` di Garuda (di situs Trio, `/services/` adalah katalog mereka sendiri — bukan temuan).
4.3.2 **Tautan internal hanya yang TERSIMPAN di konten.** Tidak ada lagi tautan otomatis render-time. Hitungan tautan internal dari konten tersimpan + verifikasi front.
4.3.3 **Jangkar hanya di teks tampak — JANGAN PERNAH di atribut alt atau figcaption.** Daftar pengecualian skrip instal WAJIB mencakup atribut alt.
4.3.4 **Jangkar wajib contiguous di raw.** Bila jangkar terbelah tag inline, jangan bungkus dengan replace posisi — perbaiki manual.
4.3.5 **Istilah definisi wajib menaut ke halaman definisi** (putusan pemilik 8 Des 2026 ~13:02, "Jadikan standar baku"). Uji: bila pembaca mengklik istilah ini, apakah ia mendapat definisi istilahnya? Bila istilah belum punya halaman definisi, jangan mengarang target — catat sebagai kesenjangan konten.
4.3.6 **Entri Referensi yatim = temuan.** Pra-gate WAJIB menjalankan cek yatim; entri yang hanya muncul 1× = yatim = hapus sebelum minta gate. Checker kanonik + verifier TIDAK memeriksa ini.
4.3.7 **Caption ditulis di paket, bukan di draf.** Setiap caption di paket instal wajib ≤25 kata per kalimat, maks 2 kalimat; awalan caption ikut dihitung dalam hitungan awalan live. Baris sumber/kredit di caption adalah LABEL, bukan kalimat.

### 4.4 Fakta dan angka

4.4.1 **Fakta dan angka terverifikasi ke sumber; tidak ada klaim tanpa sumber.** Angka harus bisa dilacak ke sumber bernama dan tanggalnya — 0 angka tanpa sumber dan tanpa tanggal di badan artikel (sumber lengkap tetap di Referensi).
4.4.2 **Kepadatan data ≥3 angka per 100 kata — HANYA untuk artikel evergreen/panduan.** Berita harian tidak dinilai dengan ambang ini.
4.4.3 **Sumber hanya lewat daftar Referensi; nama sumber tidak dipromosikan di badan artikel, intro, caption, atau Metodologi.**
4.4.4 **Video adalah sumber primer seutuhnya** — yang diucapkan di dalamnya DAN yang terlihat dan terdengar (suasana, detail adegan, tindakan, bunyi, kerumunan). Yang dikutip harus benar-benar ditonton/didengar dan dicatat apa adanya, dengan atribusi (video + menit bila relevan); video yang dipakai masuk Referensi.
4.4.5 **Nama tempat yang tidak dikenal umum disertai wilayahnya** ("Rejang Lebong, Bengkulu" — bukan sekadar "Rejang Lebong").

### 4.5 Sapuan kalimat (checker kanonik)

4.5.1 **Checker kanonik adalah pra-gate WAJIB setiap draf sebelum minta gate.** Sapuan pra-gate WAJIB memuat teks lama artikel itu sendiri — sapuan tanpa teks lama TIDAK SAH untuk meminta gate refresh. Set sapuan wajib mencakup: teks lama, refresh + statistik berpasangan, pilot-definisi, teks lama pilar (untuk draf klaster), sumber eksternal utama, dan draf saudara paralel. Set WAJIB mengecualikan salinan draf target itu sendiri.
4.5.2 **Lengan sapuan yang mengikat — satu pasangan adalah temuan bila memenuhi SATU lengan ini:**
| Lengan | Ambang |
|---|---|
| 1 | LCR ≥8 |
| 2 | difflib ≥0,80 |
| 3 | difflib ≥0,66 dengan LCR ≥6 |
| 4 | difflib ≥0,60 dengan LCR ≥7 |
Terhadap teks lama, hanya lengan kuat yang berlaku. Kutip HANYA angka yang diverifikasi sendiri dari keluaran alat yang dibaca, DAN sebut metodenya (mentah vs terdedup — dua metode, dua angka, keduanya benar dalam metodenya).
4.5.3 **Difflib asimetris — hitung kedua urutan.** Bila dua hitungan "benar" atas pasangan yang sama berselisih, hitung KEDUA urutan sebelum menuduh salah satunya salah — yang berlaku angka draf-yang-digate sebagai argumen pertama; selisih <0,05 dengan LCR sama TIDAK mengubah adjudikasi.
4.5.4 **LCR checker vs LCR QC — yang mengikat hitung ulang QC.** LCR checker = LCR room + 1 secara sistematis (bila larian yang sama mengandung batas tanda baca yang dipisah metode room) — jadi band lengan ke-4 checker (LCR ≥7) dinilai dengan LCR ROOM/QC, bukan LCR checker. Metode LCR mengikat QC MEMPERTAHANKAN tanda baca dan peka huruf besar/kecil.
4.5.5 **Titik buta checker — ketahui sebelum mengutip angkanya.**
- Checker HANYA menampilkan 20 pasangan teratas — pasangan ke-21 ke bawah TIDAK tampil meski in-band. "20 pasangan" dari satu run bukan bukti tidak ada pasangan ke-21.
- Checker mengecualikan berkas pembanding yang basenamenya sama dengan draf target — klaim "0 temuan vs teks arsip lama" adalah artefak bila basenamenya sama.
- Checker hanya menangkap ~23% retensi — untuk setiap gate refresh, verifikasi pra-gate WAJIB menjalankan sapuan kalimat-vs-kalimat PENUH vs teks-lama; checker saja TIDAK SAH sebagai bukti bersih retensi.
- LiveParser checker menggugurkan setiap `<p>` yang mengandung tag inline penutup — hitungan live checker adalah BATAS BAWAH, jangan kutip sebagai hitungan lengkap. Penghitung kanonik mandiri tidak punya lubang ini.
- Checker mengecualikan seluruh rentang heading FAQ (paragraf penutup sesudah FAQ ikut terkecuali), buta terhadap judul Ringkasan "…in Short", dan buta sesudah Referensi.

### 4.6 Hitungan awalan

4.6.1 **Metode gabungan (mengikat): prosa = SEMUA blok paragraf + butir Ringkasan + jawaban FAQ + Metodologi.** Butir daftar lain (bernomor/bertanda di luar Ringkasan) = keranjang terpisah maks 3×. Dikecualikan: judul, baris tabel, blok kode, Referensi, TOC.
4.6.2 **Batas: awalan yang sama maks 2× di prosa, maks 3× di butir daftar** (putusan pemilik 14 Nov 2026 16:35).
4.6.3 **Butir daftar di bawah `## Metodologi` adalah PROSA** (bukan keranjang daftar). Penghitung yang mengecualikan seksi Methodology MENYEMBUNYIKAN PELANGGARAN.
4.6.4 **Penunjuk navigasi ("Baca juga:", "Lihat juga:", "Pelajari juga:", "Baca:") BUKAN prosa** — dikecualikan dari hitungan.
4.6.5 **Caption tabel dikecualikan — DUA bentuk tanda baca.** Penghitung WAJIB mengecualikan `<p>` caption tabel yang cocok dengan `Tabel \d+[.:]` — "Tabel N." (titik) DAN "Tabel N:" (titik dua) — dalam tiga bentuk: polos, miring, tebal.
4.6.6 **Aturan stem (mengikat QC): stem = token pertama PENUH dengan tanda baca menempel, KECUALI tanda akhir kalimat (. ? ! ") yang dikupas.** "Order," ≠ "Order", tetapi "No." = "No". Reduplikasi X-X → kata dasar ("Angka-angka" → "Angka"); stemming "-nya" digabung ke kata dasar. Label bold-lead yang menyatu dengan kalimat isi DIHITUNG sebagai awalan. Pertanyaan FAQ dikecualikan dari prosa, jawaban FAQ tetap prosa.
4.6.7 **Penghitung awalan kanonik WAJIB pra-gate + LOLOS (exit 0); hitungannya MENGIKAT.** LOLOS 0 checker TIDAK membebaskan hitungan alat ini. QC WAJIB menghitung awalan prosa manual atas SEMUA butir Ringkasan/Summary apa pun judul H2-nya.

### 4.7 Pengecualian — kelas bukan-temuan

4.7.1 **Kelas bukan-temuan yang tertulis HANYA: judul cluster, rangka Metodologi, pertanyaan FAQ, caption tabel.** "Kelas retensi refresh" adalah klaim room, BUKAN kelas adjudikasi tertulis.
4.7.2 **Rangka/templat rumah BUKAN temuan meski difflib in-band.** Termasuk: kalimat template perawatan rumah yang dipakai puluhan draf; baris penutup rumah ("Tim kami membantu dari desain sampai X jadi."); kalimat bingkai/alamat/WA/layanan; kalimat E-E-A-T "Pemeriksaan akhir draf ini memakai lensa E-E-A-T." — ARTEFAK TEMPLAT BATCH-WIDE, JANGAN PERNAH DITULIS ULANG.
4.7.3 **Jangkar silang verbatim yang diwajibkan = artefak.** Kalimat penunjuk tautan internal (bingkai + jangkar verbatim yang dimandatkan) BUKAN temuan — tanpa jangkarnya, pasangannya bukan temuan.
4.7.4 **Artefak lain (bukan temuan):** baris "Sumber: …" yang langsung mengikuti tabel (dikecualikan dari kolam prosa); baris sumber/kredit di caption (LABEL, bukan kalimat); baris metadata header, baris gambar, garis `---`, komentar HTML; kalimat pengantar tabel yang hanya frasa cakupan struktural seri.
4.7.5 **Setiap pasangan lengan ke-4 (difflib ≥0,60 + LCR ≥7) harus diadjudikasi per pasangan** (bingkai standar vs temuan) — tidak bisa dinihilkan oleh "ambang sapuan room".

## 5. Anti-pola — tulisan terasa manusia, bukan AI

5.1 **Tesis.** "Tulisan yang manusiawi dan tulisan yang bernilai berasal dari sumber yang sama: pengalaman dan penilaian penulisnya." "Tulisan yang terpola adalah tulisan yang bisa ditulis siapa saja, kapan saja, tentang apa saja — tinggal ganti nama topiknya. Tidak ada jejak orang di dalamnya." Uji intinya: **bila nama penulis dan nama situsnya ditukar, dan artikelnya tetap terasa sama — artikel itu belum manusiawi dan belum bernilai.** Standar ini tidak mengukur alat yang dipakai menulis — AI boleh membantu riset, draf, dan hitungan; yang dinilai adalah teks yang terbit.
5.2 **Larangan yang dapat dihitung — 0 toleransi.**
1. Pembuka definisi ("X adalah…") — 0. Pembuka harus memuat focus keyword dan membawa fakta, adegan, atau pertanyaan yang spesifik.
2. Pembuka yang berpola sama dengan artikel lain — 0. Tiap artikel pembukanya unik dan bervariasi.
3. Penutup template — 0. Tiap penutup beda bentuknya: tips, pertanyaan, pendirian, adegan, gambaran hasil.
4. Frasa klise — 0 di prosa (§5.3).
5. Awalan kalimat berulang — maks 2× di prosa, maks 3× di butir daftar (§4.6).
6. Kalimat generik yang lolos uji pindah artikel — 0.
7. Pengulangan frasa/jangkar yang sama — terutama di paragraf yang berdekatan.
8. Label meta yang mengumumkan isi ("Pendirian artikel ini:", "Kesimpulan artikel ini:", "Artikel ini akan membahas…") — 0. Pendirian dinyatakan langsung, bukan diumumkan.
9. Kalimat yang mengungkapkan bantuan AI — 0 di artikel mana pun, termasuk Metodologi.
10. Isi dapur redaksi — 0 di badan artikel (sejarah editorial situs sendiri, artikel lama yang keliru, bahwa artikel ini refresh/perbaikan, proses kerja redaksi). Pelanggaran adalah temuan dan GAGAL di gate.
5.3 **20 frasa klise yang dilarang — 0 di prosa.** "di era digital", "penting untuk dicatat", "tidak dapat dipungkiri", "sebagai kesimpulan", "dalam dunia yang terus berkembang", "secara keseluruhan", "sangat penting", "menjadi salah satu", "perlu diingat bahwa", "tidak hanya itu", "dengan demikian", "dalam era modern", "dapat disimpulkan bahwa", "perlu diketahui", "sebagai penutup", "tak heran", "menariknya", "yang perlu diperhatikan", "di era modern", "dalam dunia modern". CATATAN SUMBER: §11.2.4 Standar Artikel Komprehensif hanya menyebut 5 frasa + "dst." — daftar lengkap 20 di atas dari Laporan Audit #3 (daftar kerja 20 frasa klise). Pengecualian TERCATAT: "di era digital" 1× di baris tautan wajib ke pilar Bunda Usaha (putusan pemilik 14 Nov 2026 16:52).
5.4 **6 pola tulisan AI yang dicari QC.**
1. Awalan kalimat berulang.
2. Ritme terlalu rapi/simetris — paragraf dan kalimat yang seragam panjangnya.
3. Kalimat generik yang bisa pindah artikel.
4. Pembuka definisi generik ("X adalah…").
5. Penutup template ("Sebagai kesimpulan…").
6. Tanpa pendirian tegas / tanpa ketidaktahuan jujur.
5.5 **Ritme tidak boleh rata — variasikan panjang kalimat dan paragraf dalam batas yang ada.** Perangkat RANDOM: gaya, struktur paragraf, dan ritme tidak berpola — perangkat dipakai bergerombol di satu bagian lalu hilang berparagraf-paragraf; dua bagian yang terasa kembar harus diubah salah satunya. "Ini bagian dari identitas, bukan kekacauan." Satu pendirian tegas per artikel. Fakta spesifik bertanggal + sumber bernama di badan. Ketidaktahuan jujur di tengah artikel. Kutipan verbatim dengan atribusi. Daftar harus diakhiri pilihan penulis. Saran menyebut SIAPA cocok dan SIAPA tidak. Biaya ditulis jujur. Diukur dengan `cek-ritme-paragraf.py` (lihat §4.1.7 untuk ambang, kalibrasi, dan pengecualian arah pendek) — alat ini WAJIB dijalankan di gate draf dan live, bukan hanya dinilai manual.
5.6 **11 uji manusiawi — dinilai MANUAL oleh QC (di luar gate otomatis), masing-masing YA/TIDAK + bukti kalimatnya (kutip kalimatnya).** Hasil uji manual dilaporkan BERSAMA hasil gate, supaya pemilik bisa menilai di HP. Penilaian pemilik di HP tetap menjadi uji terakhir untuk tiap artikel.
| # | Uji | Lolos bila |
|---|---|---|
| 1 | Uji pindah artikel | TIDAK — kalimat hanya masuk akal di artikel ini (nama, angka, tanggal, tempat, kejadian spesifik) |
| 2 | Uji tukar nama | TIDAK — artikel hanya bisa ditulis situs ini, dengan pengalaman dan pendiriannya |
| 3 | Uji satu kalimat | YA — ada ≥1 kalimat berisi pengalaman, pengamatan, atau penilaian yang spesifik |
| 4 | Uji kerangka | TIDAK — urutan bagian lahir dari isi dan logikanya sendiri, bukan dari template |
| 5 | Uji pembuka | TIDAK — pembuka terikat pada fakta atau adegan artikel ini |
| 6 | Uji pulang | YA — satu hal yang pembaca bawa pulang, bisa dijawab satu kalimat dan tertulis eksplisit |
| 7 | Uji "kenapa tidak Google saja" | YA — ada ≥1 hal yang hanya ada di sini: data, pengalaman, atau pendirian sendiri |
| 8 | Uji kejujuran | YA — ada bagian yang mengakui batas, kegagalan, atau biaya |
| 9 | Uji keputusan | YA — ada kalimat yang menyatakan pilihan dan alasannya, bukan netral di semua hal |
| 10 | Uji bukti | YA — setiap klaim penting punya bukti yang terlihat; klaim tanpa bukti ditandai jujur sebagai pendapat/pengalaman |
| 11 | Uji tuntas | TIDAK — pembaca tidak perlu mencari sumber lain untuk pertanyaan yang sama |
5.7 **Keunikan kerangka — butir gate.** QC memetakan kerangka artikel (urutan H2, jenis pembuka, jenis penutup) dan membandingkannya dengan artikel lain satu klaster + dengan situs referensinya. Bila kerangka sama dengan artikel lain atau menyalin struktur referensi: gate GAGAL, artikel dikembalikan untuk dirombak. Aturannya: satu artikel, satu situs referensi (tidak dicantumkan di Referensi, tidak disebut di badan; QC mencatatnya internal); tidak ada dua artikel dalam satu klaster berbagi urutan/kerangka H2 yang sama; tiap artikel wajib punya minimal satu bagian yang hanya ada di artikel itu; pembuka dan penutup bervariasi; struktur referensi tidak disalin (substansi diadaptasi, disusun ulang, ditulis ulang, fakta diverifikasi ulang, referensi luar negeri dilokalkan). Berlaku semua artikel abadi (pilar, klaster, refresh); tidak berlaku berita harian; pilar yang sudah terbit tidak dirombak.
5.8 **Detektor AI hanya sinyal pendukung, bukan vonis** (putusan pemilik 14 Nov 2026 15:42). Skor detektor (GPTZero dan sejenisnya) sering salah, terutama untuk bahasa Indonesia. Vonisnya tetap pola yang dihitung manusia/QC.
5.9 **Bernilai tinggi = pembaca pulang dengan sesuatu yang bisa dipakai.** Satu dari lima ini harus ada dan bisa ditunjuk letaknya: sebuah keputusan; sebuah angka yang mengubah rencana; sebuah peringatan; sebuah langkah yang bisa langsung dikerjakan; sebuah fakta yang tidak ditemukan di tempat lain. Bila pembaca tidak bisa menyebut satu pun dari lima itu — artikelnya belum bernilai, betapa pun rapi tulisannya. Artikel yang bernilai harus komprehensif (menjawab seluruh pertanyaan wajar dari topiknya) dan tuntas (tidak ada bagian yang menggantung).
5.10 **Standar Penulisan Manusiawi adalah FINAL (16 Nov 2026 23:44).** Dua pilot lolos tanpa catatan di HP pemilik: #1 Malin Kundang ("Terasa manusia, lanjutkan" — dengan catatan "belum begitu yakin") dan #2 Cara Mengurus Paspor ("Terasa manusia dan bisa diandalkan" — tanpa catatan). Penilaian pemilik di HP tetap menjadi uji terakhir untuk tiap artikel.

## 6. Cara menulis laporan gate

6.1 **Gaya laporan: SINGKAT, per topik** (perintah pemilik 14 Nov 2026 15:37: "Laporan jangan panjang2 ya", "Singkat2 per topik"). Ringkas per topik; detail lengkap tetap di berkas laporan. Per artikel: lolos/gagal + pola yang ditemukan + hitungannya (bukan sekadar "terasa AI"). Per audit: jumlah artikel diperiksa, % lolos, pola paling sering muncul, daftar perbaikan dengan status.
6.2 **Baris papan ditulis SEBELUM checker diluncurkan (saat permintaan diterima), bukan sesudah verdict** — jadi item yang tertunda selalu terlihat di sapuan. Laporan checker tanpa baris papan yang cocok = verdict belum terkirim — periksa itu tiap kali membuka papan. **Verdict dikirim di giliran yang sama dengan laporan checker dibaca — jangan menunda ke giliran berikut.**
6.3 **Bukti WAJIB — tanpa bukti, SELESAI ditolak.** Bukti berupa md5 dari disk (dihitung di giliran yang sama), URL live, atau nomor baris laporan. md5 permintaan = md5 atas berkas AKHIR di disk. Laporan lisan tanpa bukti tidak mengunci status.
6.4 **Laporan pekerja bukan bukti.** Induk WAJIB menjalankan sapuan sendiri atas berkas yang ada di disk di giliran yang sama — laporan sapuan pekerja TIDAK PERNAH menjadi bukti cakupan/angka. "CEK DAN CEK ULANG SEBELUM MELAPOR" — periksa ulang dari sumber segar yang independen.
6.5 **Tempat laporan.** Temuan ditulis di `files/laporan-audit-NN-*.md`; perbaikan masuk antrean kerja biasa. Laporan gate disimpan di papan QC (`antrean-qc.md`) dengan nomor board-nya.
6.6 **QC tidak mengedit artikel.** Setiap temuan disertai instruksi edit yang persis (bagian mana, kalimat mana, diganti apa — tanpa ubah judul/tanggal/kategori/foto/fakta/angka) untuk dikerjakan lewat tugas browser. Perbaikan gaya tidak boleh mengubah fakta, angka, atau tanggal. Bila fakta diragukan, verifikasi dulu.
6.7 **Sapuan antrean QC tiap 2 jam, hanya bersuara bila ada item >4 jam.** Pemasangan di tangan QC.

## 7. Perkakas

7.1 **Tiga alat R&D kanonik + dua alat verifikasi paket — semuanya WAJIB dipakai sesuai jenis gate.** Bila angka alat bertentangan dengan putusan adjudikasi yang sudah ada, PUTUSAN ADJUDIKASI yang berlaku. Gate-0 hanya INFORMATIF, bukan gerbang keras — draf tanpa sertifikat tetap diterima QC.

| Alat | Path | Apa yang diperiksa | Stempel |
|---|---|---|---|
| Checker kanonik | `~/workspace/rnd/checker-kanonik/checker-kanonik.py` | Pasangan kalimat duplikat/verbatim (difflib + LCR) vs set pembanding; pra-gate WAJIB setiap draf | md5 `b5a3786a` (8 Des 2026, diverifikasi dari disk) |
| Penghitung awalan kanonik | `~/workspace/rnd/tiga-ide-baru/penghitung-awalan-kanonik.py` | Awalan kalimat, metode gabungan (§4.6); hitungannya MENGIKAT; WAJIB pra-gate + LOLOS (exit 0) | md5 `176f190d` (8 Des 2026, diverifikasi dari disk) |
| Checker paragraf | `~/workspace/cek-aturan-paragraf.py` | Paragraf maks 2 kalimat, target 20–25 kata/kalimat | md5 `a6366c0c` (8 Des 2026, diverifikasi dari disk) |
| Cek ritme paragraf | `~/workspace/rnd/cek-ritme-paragraf.py` | Ritme paragraf seragam (pola AI #2, §4.1.7/§5.5); WAJIB di gate draf + live; exit 1 = SERAGAM (temuan), exit 0 = LOLOS/WASPADA | md5 `5ae58adc` (8 Des 2026, diverifikasi dari disk) |
| Package verifier | `~/workspace/rnd/package-verifier/verifikasi-paket.py` | Paket instal: isi + media (md5) + tautan; gerbang pra-instal setiap paket | md5 `db455d40` (8 Des 2026, diverifikasi dari disk) |
| Cek graf pra-put | `~/workspace/rnd/cek-graf/cek-graf-pra-put.py` | **GARUDA SAJA.** Jangan putus satu-satunya tautan masuk terindeks artikel lain; klaster gelap wajib tambah tautan ke artikel yatim. Exit 0 LOLOS, 2 GAGAL, 3 GALAT | md5 `2fb43298` (8 Des 2026, diverifikasi dari disk) |
| gate.py | `~/workspace/qc-gate/gate.py` | `check-draft` (gaya draf) dan `check-live` (HTTP 200, judul/tanggal, `<p>`, gambar, tautan); gagal = berhenti, exit 1 | README di `~/workspace/qc-gate/README.md` |

7.2 **Manifest set sapuan WAJIB dilampirkan pada setiap permintaan gate.** Salinan draf target itu sendiri (`.bak-pre-qc*`) dikeluarkan dari set.
7.3 **Angka sapuan dikutip HANYA dari keluaran alat yang dibaca, DAN sebut metodenya** (mentah vs terdedup). Jangan pernah teruskan angka sapuan koordinator tanpa memeriksa; bila dua sumber berselisih, selidiki sebelum mengirim gate.
7.4 **Hitungan paralel bisa diam-diam gagal di sebagian item.** Untuk hitungan yang dikutip, JANGAN pakai run paralel tanpa laporan error per item — yang berlaku hitungan sekuensial dengan error eksplisit per item + cek ulang.

## Lampiran A — Templat permintaan gate

```markdown
# Permintaan Gate — <judul artikel> (<slug>, post <ID>)

- Situs: <nama situs>
- Jenis gate: draf / live / light re-gate / light re-gate diff-only
- URL live: <URL>
- Berkas yang digate: <path di disk>
- md5 berkas (dihitung di giliran yang sama): <md5>
- Set sapuan (MANIFEST dilampirkan): <daftar berkas pembanding>
- Alat yang sudah dijalankan: checker kanonik (exit <n>) / penghitung awalan (exit <n>) / paragraph checker (exit <n>)
- Perbaikan yang digate ulang (bila light re-gate): <apa yang diubah sejak TIDAK LOLOS>
- Observasi P3 yang sudah dicatat: <bila ada>
```

## Lampiran B — Templat laporan gate

```markdown
# Laporan Gate — <judul artikel> (<slug>)

- Verdict: LOLOS 0 / TIDAK LOLOS <N>
- Board: <nomor board>
- Tanggal: <tanggal + jam>
- Pemeriksa: <nama>

## Temuan wajib
- F1 — <lokasi>: "<kutipan kalimat>" — perbaikan: <bagian mana, kalimat mana, diganti apa>
- F2 — ...

## Observasi P3 (bukan penghalang)
- P3-1 — <pelanggaran pra-ada>: <lokasi + bukti>

## Uji manusiawi (§5.6)
- 11 uji: <YA/TIDAK per uji + bukti kalimatnya>

## Bukti
- md5 berkas (dari disk, giliran yang sama): <md5>
- URL live: <URL>
- Laporan checker: <path berkas>
```

## Lampiran C — Daftar periksa satu halaman (gate live)

- [ ] Paragraf live terpisah rapi; 0 kalimat menempel (§4.1.1)
- [ ] Paragraf maks 2 kalimat; 20–25 kata/kalimat (§4.1.2)
- [ ] Ritme paragraf tidak seragam — cek-ritme-paragraf.py LOLOS (§4.1.7, §5.5)
- [ ] TOC utuh: `<li` = `</li>`, `<<` 0×, `li>` telanjang 0× (§4.1.3)
- [ ] Judul dan tanggal benar (§4.1.4)
- [ ] Excerpt = meta description persis (§4.1.5)
- [ ] FAQ tepat 5 (§4.1.6)
- [ ] Gambar baru WebP <102.400 byte; jejak AI 0 (§4.2.1, §4.2.5)
- [ ] Featured + alt terisi; Referensi hidup (HTTP 200) (§4.2.2)
- [ ] Media lama tidak dihapus tanpa konfirmasi (§4.2.3)
- [ ] Semua tautan hidup; tautan internal dari konten tersimpan (§4.3.1–4.3.2)
- [ ] Jangkar hanya teks tampak, contiguous di raw (§4.3.3–4.3.4)
- [ ] Istilah definisi → halaman definisi (§4.3.5)
- [ ] 0 entri Referensi yatim (§4.3.6)
- [ ] Fakta + angka terverifikasi ke sumber bernama + tanggal (§4.4.1)
- [ ] Checker kanonik LOLOS 0; set sapuan memuat teks lama (§4.5.1)
- [ ] Penghitung awalan LOLOS 0; hitungan manual Ringkasan sudah (§4.6.7)
- [ ] 0 frasa klise di prosa; 0 pembuka definisi; 0 penutup template (§5.2–5.3)
- [ ] 11 uji manusiawi dijawab + bukti kalimat (§5.6)
- [ ] Kerangka tidak sama dengan artikel seklaster / referensi (§5.7)
- [ ] Baris papan ditulis SEBELUM checker (§6.2)
- [ ] Verdict dikirim di giliran yang sama laporan dibaca (§6.2)

## Lampiran D — Stempel sumber

Tiap bagian yang disalin dicatat di sini. Bila sumber berubah, R&D menyalin perubahan dan memperbarui stempel; pemeriksa TIDAK menyalin sendiri.

| Bagian berkas ini | Dokumen sumber | Stempel (tanggal + md5) |
|---|---|---|
| §1, §2.1–2.2, §4.1–4.2, §6.1, §6.5 (piagam, jenis gate, checklist, laporan) | `~/workspace/goals/divisi-pemantau-kualitas/GOAL.md` | 8 Des 2026, md5 `b2045094` |
| §2.1–2.2, §5.4, §7 (strategi anti-AI, gate.py) | `~/workspace/goals/divisi-pemantau-kualitas/files/strategi-konsep-qc-anti-ai.md` | 8 Des 2026, md5 `f14a2e96` |
| §5.7 (keunikan kerangka) | `~/workspace/goals/divisi-pemantau-kualitas/files/standar-keunikan-artikel.md` | 8 Des 2026, md5 `b9312dba` |
| §1.7, §5.1–5.2, §5.5–5.6, §5.9–5.10 (manusiawi) | `~/workspace/konsep-standar-penulisan-manusiawi.md` | 8 Des 2026, md5 `6663b498` |
| §5.1–5.4, §5.7 (komprehensif §11) | `~/workspace/your_files/standar-artikel-komprehensif.md` | 8 Des 2026, md5 `bd7ecbea` |
| §3, §4.5–4.7, §6.2–6.4 (aturan gate) | `~/AGENTS.md` | 8 Des 2026 (tanpa md5 — berkas hidup) |
| §0.3, Lampiran F (pola penulisan untuk awam) | `~/workspace/rnd/standar-refresh-artikel-definisi-garuda.md` | 8 Des 2026, md5 `35b23a2d` |

## Lampiran E — Glosarium (semua istilah internal, satu kalimat per istilah)

| Istilah | Arti |
|---|---|
| Gate | Pemeriksaan QC sebelum artikel boleh disebut "selesai". |
| Gate draf | Gate atas draf sebelum terbit — memeriksa gaya draf. |
| Gate live | Gate atas halaman yang sudah terbit — memeriksa HTML live. |
| Light re-gate | Gate ulang sesudah TIDAK LOLOS, atas draf/artikel yang sudah diperbaiki — sapuan set penuh diulang. |
| Light re-gate diff-only | Re-gate live yang hanya memeriksa diff/perbaikan spesifik itu, bukan gate penuh. |
| Lane | Jalur/antrean pemeriksaan QC (mis. lane-4); nomornya ada di board. |
| Board | Nomor antrean QC untuk satu pemeriksaan (mis. Board 829). |
| LOLOS 0 | Verdict QC: 0 temuan wajib sesudah adjudikasi — pemeriksaan ini lolos. |
| TIDAK LOLOS N | Verdict QC: N temuan wajib (F1…FN) — harus diperbaiki. |
| Temuan (F1…FN) | Pelanggaran wajib yang bernomor, dengan lokasi, bukti kalimat, dan perbaikan yang diminta. |
| Observasi P3 | Pelanggaran pra-ada (sudah ada sebelum pekerjaan yang digate) — dicatat untuk gate penuh masa depan, BUKAN penghalang lolos. |
| Checker kanonik | Alat pemeriksa pasangan kalimat duplikat/verbatim (difflib + LCR) vs set pembanding. |
| Penghitung awalan | Alat hitung awalan kalimat, metode gabungan (prosa maks 2×, daftar maks 3×). |
| Paragraph checker | Alat pemeriksa aturan paragraf (maks 2 kalimat, 20–25 kata/kalimat). |
| Package verifier | Alat verifikasi paket instal (isi + media + tautan) sebelum dipasang. |
| Cek graf | Alat cek keterjangkauan Garuda: memastikan paket tidak memutus satu-satunya tautan masuk artikel lain. |
| gate.py | Alat gate otomatis: `check-draft` (gaya draf) dan `check-live` (halaman live). |
| LCR | Longest Common Run — rangkaian kata terpanjang yang sama persis antara dua kalimat. |
| Difflib | Skor kemiripan dua kalimat (0–1) dari SequenceMatcher. |
| Lengan sapuan | Satu dari empat ambang pasangan temuan (LCR ≥8; difflib ≥0,80; ≥0,66+LCR ≥6; ≥0,60+LCR ≥7). |
| Sapuan | Pemeriksaan pasangan kalimat draf vs set pembanding dengan checker. |
| Set sapuan | Kumpulan berkas pembanding (teks lama, saudara seklaster, sumber eksternal) + MANIFEST-nya. |
| Retensi | Kalimat lama yang tertinggal di draf baru tanpa ditulis ulang. |
| Awalan | Kata pertama sebuah kalimat (stem) — yang dihitung kemunculan berulangnya. |
| Prosa | Kalimat di blok paragraf + butir Ringkasan + jawaban FAQ + Metodologi. |
| Daftar | Butir daftar bernomor/bertanda di luar Ringkasan — keranjang terpisah (maks 3×). |
| Stem | Token pertama penuh dengan tanda baca menempel, kecuali tanda akhir kalimat (. ? ! ") yang dikupas. |
| Rangka rumah | Kalimat template/boilerplate rumah yang dipakai banyak artikel — BUKAN temuan meski in-band. |
| Artefak | Tulisan yang tampak seperti temuan tetapi berasal dari template/aturan yang diwajibkan — BUKAN temuan. |
| Jangkar | Teks yang diklik pada sebuah tautan. |
| Excerpt | Ringkasan singkat artikel, tampil sebagai subtitle di bawah judul — harus sama persis dengan meta description. |
| Meta description | Deskripsi 140–160 karakter untuk hasil pencarian; wajib memuat focus keyword verbatim. |
| Slug | Alamat URL artikel (mis. `apa-itu-backlink`). |
| Focus keyword | Kata kunci utama artikel — ditentukan di awal dari riset, tidak pernah diubah agar cocok judul. |
| H1 / H2 / H3 | Judul utama artikel / judul seksi / sub-judul seksi. |
| TOC | Daftar isi artikel. |
| FAQ | Pertanyaan yang sering ditanyakan + jawabannya; tepat 5 di artikel definisi/panduan/statistik. |
| Referensi | Daftar sumber di akhir artikel; tiap entri harus dipakai di badan. |
| Orphan Referensi | Entri Referensi yang hanya muncul 1× (tidak dipakai di badan) — temuan, hapus sebelum minta gate. |
| Media WebP | Format gambar wajib untuk gambar baru (lossy ~80 <102.400 byte; lossless untuk logo/transparan). |
| SI | Server kerja (sorax/zubai) tempat instal Garuda dijalankan — bukan cloud browser. |
| REST | Antarmuka WordPress untuk membaca/menulis isi artikel lewat API (bukan lewat editor). |
| PUT / content.raw | Cara menyimpan isi artikel lewat REST: isi mentah (`content.raw`), bukan tampilan (`content.rendered`). |
| GSC | Google Search Console — tempat permintaan indeks artikel diajukan lewat antrean. |
| FIFO | Antrean urut masuk-keluar (first in, first out) — yang antre duluan dilayani duluan. |
| Yatim | Artikel tanpa tautan masuk dari artikel lain yang relevan. |
| Klaster | Kelompok artikel se-topik; artikel payung = artikel klaster yang menaungi topik itu. |
| "Baca juga:" | Baris tautan di akhir seksi, menunjuk ke artikel payung topik seksi itu. |
| Tautan kontekstual | Tautan di dalam kalimat badan artikel. |
| Nofollow | Atribut tautan yang menyuruh mesin pencari tidak mengikuti tautan itu — bukan untuk tautan internal. |
| JSON-LD / FAQPage | Data terstruktur di halaman (mis. skema FAQ) — diperiksa di dalam blok JSON-LD, bukan di teks halaman. |
| MD5 | Sidik jari berkas — dua berkas dengan md5 sama berarti isinya identik. |
| Verbatim | Kata demi kata sama persis (tanpa diubah satu huruf pun). |
| Dapur redaksi | Kalimat tentang sejarah/proses editorial situs sendiri — dilarang di badan artikel. |
| Perangkat RANDOM | Gaya/ritme yang dipakai bergerombol di satu bagian lalu hilang berparagraf-paragraf — bukan penyebaran merata. |
| Detektor AI | Alat penilai "kemungkinan AI" (mis. GPTZero) — hanya sinyal pendukung, bukan vonis. |
| Uji manusiawi | 11 uji §5.6 yang dinilai MANUAL oleh QC (YA/TIDAK + bukti kalimat). |
| Baris papan | Baris di `antrean-qc.md` untuk satu item gate — ditulis SEBELUM checker diluncurkan. |
| Antrean QC | Daftar item gate yang menunggu/dalam pemeriksaan; disapu tiap 2 jam. |
| Room | Chat kerja per topik (Garuda Website, QC, SI, R&D, PBN). |
| Cron | Pekerjaan terjadwal yang berjalan otomatis (mis. sapuan antrean QC tiap 2 jam). |

## Lampiran F — Contoh artikel yang sudah jadi (URL live, terverifikasi 8 Des 2026)

Buka dan baca artikel-artikel ini sebelum mengerjakan gate pertama Anda. Inilah hasil akhir yang lolos — bandingkan pekerjaan yang Anda gate dengan contoh ini, bukan dengan bayangan Anda sendiri. Semua URL di bawah ini diverifikasi live 8 Des 2026 (REST publik, judul + tanggal modified cocok; dua URL Wow Japan diverifikasi live 8 Des 2026 dari room Wow Japan). Bila satu URL tidak bisa dibuka saat Anda membacanya, laporkan — jangan ganti dengan URL lain dari ingatan.

| Artikel | URL live | Verdict gate |
|---|---|---|
| Video SEO | https://www.garuda.website/blog/apa-itu-video-seo/ | LOLOS 0 gate live (Board 823); perbaikan 6 tautan LOLOS 0 (Board 829) |
| Apa Itu TLD | https://www.garuda.website/blog/apa-itu-tld/ | LOLOS 0 gate live (Board 822) |
| Mobile First Indexing | https://www.garuda.website/blog/apa-itu-mobile-first-indexing/ | LOLOS 0 gate live (Board 824) |
| Algoritma Google | https://www.garuda.website/blog/apa-itu-algoritma-google/ | LOLOS 0 gate live (Board 827, sesudah perbaikan satu temuan) |
| Apa Itu Buyer Persona | https://www.garuda.website/blog/apa-itu-buyer-persona/ | LOLOS 0 gate live (Board 828) |
| Statistik Core Web Vitals 2026 | https://www.garuda.website/blog/statistik-core-web-vitals/ | LOLOS 0 gate live (Board 790) |
| Osaka Castle | https://wowjapan.asia/osaka-castle/ | LOLOS 0 gate live (Board 837) |
| Dotonbori | https://wowjapan.asia/dotonbori/ | LOLOS 0 gate live (Board 841) |

## Riwayat putusan pemilik yang dicatat di standar ini

| Tanggal | Putusan | Letak |
|---|---|---|
| 12 Nov 2026 | Divisi QC dibentuk ("Buat satu divisi khusus untuk membangun memantau pekerjaan kita") | §0.1.1 |
| 13 Nov 2026 19:01 | QC berlaku untuk seluruh pekerjaan kita — tidak ada pengecualian per situs | Header, §0.1 |
| 14 Nov 2026 15:37 | Laporan QC SINGKAT, per topik | §6.1 |
| 14 Nov 2026 15:42 | Detektor AI hanya sinyal pendukung, bukan vonis | §5.8 |
| 14 Nov 2026 16:35 | Awalan prosa maks 2×, daftar maks 3× | §4.6.2 |
| 14 Nov 2026 16:52 | Pengecualian "di era digital" 1× di baris tautan wajib ke pilar Bunda Usaha | §5.3 |
| 16 Nov 2026 23:44 | Standar Penulisan Manusiawi FINAL (pilot Paspor lolos tanpa catatan) | §5.10 |
| 29 Nov 2026 ~20:58 | Gate-first batch baru; sapuan antrean QC tiap 2 jam | §2.3.1, §6.7 |
| 1 Des 2026 ~21:01 | Pilot tanpa pra-gate Bongda (1 bulan); diperluas ke LoD 2 Des ~02:17; ke Grace, BOC, Peduli, pezmp3 2 Des ~15:21 | §2.3.2 |
| 4 Des 2026 ~23:58 | Gate draf Garuda DITIADAKAN; QC hanya live | §0.1.4, §2.3.3 |
| 8 Des 2026 ~13:26 | Semua tautan internal manual; tidak ada lagi tautan otomatis | §0.1.5, §4.3.2 |
| 8 Des 2026 ~13:44 | Standar QC ditulis dengan perlakuan yang sama seperti standar refresh (mandiri, untuk awam/AI baru) | Header, §0.3, Lampiran E/F |
