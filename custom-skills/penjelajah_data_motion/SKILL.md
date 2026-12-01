# Penjelajah Data Motion

## Build the motion without JavaScript

- Build every visible element as plain HTML and CSS, because WordPress removes script tags when a Custom HTML block is saved and anything that only JavaScript can show stays invisible.

- Write each bar width directly in the HTML with an inline style, such as width 36.8 percent, and never set a bar width from JavaScript or from a CSS rule that starts at zero and waits for a script.

- Write each final number as plain text in the HTML, and never put a number only in a script variable or only in an animated counter that starts at zero.

- Build a year toggle with hidden radio inputs plus labels plus checked sibling selectors in CSS, with both year panels present in the HTML and the current year checked by default.

- Set every text colour explicitly in the motion CSS, because a theme heading colour can override an inherited white and leave a dark heading on a dark background.

- NEVER use a `<p>` tag anywhere inside a motion — use `<div>` or `<span>` for every line of text. The Citizen theme forces `#mvp-content-main p { color:#000 }` (an ID selector, which beats any class colour in the motion CSS), so a `<p>` inside the motion renders black on the navy background and is unreadable — proven 20 Nov 2026 on the Kriminalitas and Statistik AI motions, whose note lines looked black on phones. The same applies to the embed-box copy: it must contain the `<div>` version, never the `<p>` version.

- Keep the container at full width with a maximum of 720 pixels, let the counter cards wrap, and stack them at 560 pixels or less so the motion reflows on a phone. (Sora: grid 2 kolom di bawah 640px + angka satu baris, lihat § Sora di bawah.)

- Leave the source line out of the motion, because the sources already live in the article Referensi list.

## Wrap every motion block in wp html

- Wrap every motion block, embed box and static infographic block in wp html comments when you install it in WordPress, so the WordPress auto paragraph filter cannot touch the bare inputs and labels inside it.

- Never install a motion with bare radio inputs and labels outside a wp html block, because wpautop wraps those bare elements in p and br tags and breaks the checked sibling selector, so the tabs stop switching.

- Treat working tabs as the proof that the wrap survived, because the wp html comments do not appear in the REST rendered output or in the public HTML, so their absence there is not proof that the wrap was lost.

## Add the credit and the embed box

- Put one credit line inside the motion in the form of the article title followed by the site name as a link.

- Credit link target: Garuda Citizen — site name links to the homepage. Sora — see the Sora section below (18 Nov 2026: article title links to the article, brand links to the homepage, both #aab4cc).

- Put an embed box directly below the motion in this exact form: a readonly textarea holding the complete motion code (iframe) plus a copy button labelled "Salin kode semat" that uses an inline onclick handler, and use no script block for the copy action. NO heading text (user 18 Nov 2026: "Tidak perlu ada teks sematkan grafik ini" — the 17 Nov heading "Sematkan grafik interaktif ini di situs Anda" was removed from the format). Button colour follows the site's brand accent (Sora purple; Garuda yellow; Citizen/Bengkulu yellow #FFD400). Keep the code in the textarea identical to the motion installed on the page. (Sora: bentuknya sendiri di § Sora di bawah — kotak <pre>, bukan textarea; onclick tanpa &&.) The code field shows on ONE line only (user 18 Nov 2026, contoh screenshot Sora): textarea rows="1" wrap="off", CSS white-space:pre + overflow-x:auto + overflow-y:hidden + resize:none, height one line (~40px) — the long iframe code scrolls horizontally and never wraps to a second line.

## Verify live before calling it done

- Check the live page twice and confirm the bars, numbers, toggle panels and credit are all visible with no script present on the page.

- Click each year pill on the live page and confirm both panels show the correct numbers, then confirm the copy button reports that the code was copied.

- Count p and br elements inside each motion on the live page and require 0 of each, and compare the textarea content with the source before you call the motion done.

- Check the motion at 360 pixels and confirm no text is cut off and no bar is hidden, then report the live check before you describe the motion as finished.

## Sora — Aturan Wajib 18 Nov 2026 (khusus artikel Sora; menggantikan butir kredit/kotak semat/responsif di atas UNTUK SORA SAJA)

- Judul widget yang TAMPIL di artikel ID: "Jelajahi Data <Topik>" (contoh: "Jelajahi Data Investasi AI Asia Tenggara 2026"); artikel EN: "<Topic> Explorer". Kata "Penjelajah" DILARANG sebagai nama/judul widget dalam konten Indonesia. Nama konsep internal tetap "Penjelajah Data".

- Kredit di dalam motion (dan di salinan embed): dua tautan, keduanya style="color:#aab4cc" — ID: <a href="URL_ARTIKEL">Judul SEO artikel</a> by <a href="https://www.sora.ai.in">Sora Digital Indonesia</a>. EN: <a href="URL_ARTIKEL">Article SEO title</a> by <a href="https://www.sora.ai.in">Sora Digital</a>.

- Kotak semat (bentuk final situs): wadah class="sora-embed-box" dengan style lengkap `border:1px solid #e2e2e2;border-radius:12px;padding:20px 22px;margin:28px 0;background:#fafafa`, judul <p style="margin:0 0 8px;font-size:1rem"><strong>Sematkan grafik interaktif ini di situs Anda</strong></p> (EN: "Embed this interactive graphic on your site"), kotak kode <pre> dengan style lengkap, tombol salin satu klik berlabel "Salin kode semat". Isi salinan harus sama persis dengan kode motion.

- Onclick tombol salin JANGAN mengandung `&&` (filter WordPress mengubahnya menjadi `&#038;&#038;` dan gerbang melarang `&#038;` di script) — pakai ternari atau if-else. Tanpa blok <script> untuk aksi salin.

- Kartu: di bawah 640px pakai grid 2 kolom `grid-template-columns:repeat(2,minmax(0,1fr))`, kartu `min-width:0`, angka kartu muat SATU baris — uji dengan string angka TERPANJANG (acuan terverifikasi: "Rp1757,87 T" muat pada 0.88rem di kolom ±102px). Pakai class berpola `-explorer` (wadah), `-counters`, `-card`, `-num` supaya CSS situs (`sora-blog-styles`) berlaku.

- Verifikasi live Sora (tambahan dari gerbang umum): lebar 390px sejati tanpa overflow horizontal di seluruh halaman termasuk widget; widget diklik dua arah; tombol salin diuji klik nyata.

- Logo di gambar: logo ring v2.11 (berkas JPG kanonis attachment 2368; salinan lokal `~/workspace/blog-sora/media/logo-ring-v2.11.jpg`) — jangan menggambar ulang logo; monogram "S" kotak pensiun total.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a static infographic only for a map, a genuine interface screenshot or a real photo, and check that its text still reads at 360 pixels before you publish it.

- Keep the older seven slide motion out of a new article, because the Penjelajah Data motion replaces it rather than sitting beside it.
