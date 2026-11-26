# Panduan Cepat: Pilar – Cluster – Sub-Cluster PBN

Tujuan: satu keluarga artikel (pilar + cluster + sub-cluster) selesai dari riset sampai terbit dengan putaran gate sesedikit mungkin. Bukti yang mendasari panduan ini: batch 39 draf 26 Nov 2026 (1 cluster + 2 sub-cluster per situs × 13 situs) selesai ditulis paralel; gate pertama PBN selama ini 77% gagal (55 dari 71); tiap gagal berarti satu putaran antrean penuh — median waktu tunggu total 141 menit, 86%-nya antrean.

## 1. Satu riset untuk satu keluarga

Pilar, cluster, dan sub-cluster memakai tabel fakta dan sumber yang sama. Riset dilakukan sekali di tingkat keluarga (pilar), lalu dipakai ulang oleh cluster dan sub-cluster. Jangan riset ulang topik yang sama tiga kali.

## 2. Tulis cluster + sub-cluster dalam batch yang sama

Satu batch = 1 cluster + sub-cluster-nya, dikerjakan paralel per situs (satu pekerja per situs). Dua alasan:

- Sapuan pra-gate harus mencakup draf saudara yang ditulis paralel. Saudara yang tidak masuk set pembanding lolos dari sapuan dan baru tertangkap di gate (preseden SRT).
- Tautan silang antar keluarga bisa ditulis dari awal dengan jangkar yang benar (jangkar = judul halaman tujuan, §6.2).

## 3. Pra-gate penuh di room sebelum minta gate

Sebelum satu gate pun diminta, room menjalankan semuanya atas draf yang ada di disk:

- Checker kanonik (0 temuan).
- Alat pra-cek qc-intake v1.1 (disclaimer YMYL, bukti sitasi, jangkar, sapuan artikel live saudara).
- Sapuan lengkap: teks lama + refresh + statistik + linkable + klaster paralel + artikel live saudara.
- Hitungan awalan manual (maks 2× prosa; gabungkan bentuk "-nya" ke kata dasarnya).

Ini tuas terbesar: sebagian besar temuan gate pertama bersifat mekanis dan bisa dicegah sebelum masuk gate.

## 4. Verifikasi md5 dari disk di giliran yang sama sebelum kirim gate

Hitung md5 draf dan CATATAN dari berkas di disk, lalu tulis md5 itu di permohonan gate. Jangan salin md5 dari catatan lama atau dari laporan sebelumnya — 26 Nov 2026 tiga permohonan gate md5-nya meleset dari berkas di disk.

## 5. Media dan paket paralel per situs; instal urutan pilar dulu

- Media (gambar utama + infografik) dibuat paralel per situs sambil gate berjalan, satu pemeriksaan akhir per situs.
- Paket instal dibuat sesudah gate draf lolos (dari md5 yang lolos).
- Instal berurutan: pilar → cluster → sub-cluster, supaya tautan ke induknya langsung hidup saat terbit, bukan jadi teks polos.

## 6. Cek live dulu; tulis penanda terbit segera

- Sebelum melengkapi (media/paket) atau memasang draf apa pun, periksa daftar posting live situs itu (cocokkan judul/slug). Draf yang judul/slug-nya sudah live bukan stok — jangan dilengkapi, jangan dipasang (preseden 26 Nov 2026: 11 dari 16 draf "hampir siap" ternyata sudah terbit).
- Sesudah instal dan URL live terverifikasi 200, tulis penanda TERBIT.md di samping draf (Post ID + URL live + tanggal terbit). Tanpa penanda, dashboard menghitung artikel itu siap pasang selamanya.

## Urutan kerja satu keluarga

1. Riset keluarga sekali (tabel fakta + sumber).
2. Tulis batch: cluster + sub-cluster paralel per situs.
3. Pra-gate penuh di room (butir 3) + verifikasi md5 (butir 4).
4. Minta gate draf ke QC (keluarga diajukan bersamaan).
5. Media + paket paralel per situs.
6. Instal pilar → cluster → sub-cluster.
7. Gate live, lalu tulis penanda TERBIT.md.
