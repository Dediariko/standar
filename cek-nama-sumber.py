#!/usr/bin/env python3
"""QC nama sumber Garuda /stat — gerbang atribusi media.

Aturan (standar-garuda-stat.md §2/§11, keputusan pemilik 26 Des 2026):
Nama media yang disebut sebagai pelapor ("X melaporkan", "dilaporkan X",
anchor persis nama media, "via X" di meta sumber) WAJIB cocok dengan
domain tautannya. Sindikasi (mis. Jawawa menerbitkan ulang ANTARA/CNBC
Indonesia) wajib ditulis eksplisit: "ANTARA via Jawawa".
Menyebut pemilik data (APJII, Sensor Tower, Jakpat...) yang tautannya ke
media pelapor bukan kegagalan, tetapi peringatan: sebut juga media
pelapornya ("estimasi Sensor Tower yang dilaporkan PPC Land").

Pakai:
  python3 cek-nama-sumber.py draf-id.html draf-en.html   # berkas HTML
  python3 cek-nama-sumber.py --semua-json semua.json     # inventaris REST
Keluar 1 bila ada GAGAL (tidak boleh publish/share), 0 bila bersih.
Peringatan tidak menggagalkan, tetapi wajib dibaca pemeriksa.
"""
import sys, json, re, html, pathlib
from urllib.parse import urlparse

# nama media pelapor -> potongan domain yang sah untuk nama itu
MEDIA = {
    'ANTARA': ['antara'], 'Antaranews': ['antara'], 'Kompas': ['kompas'],
    'Detik': ['detik'], 'CNBC': ['cnbc'], 'Tempo': ['tempo.co', 'tempo.com'],
    'Republika': ['republika'], 'Investor Daily': ['investor.id'],
    'Investor.id': ['investor.id'], 'Validnews': ['validnews'],
    'GoodStats': ['goodstats'], 'Databoks': ['databoks', 'katadata'],
    'Katadata': ['katadata'], 'Bisnis Indonesia': ['bisnis.com'],
    'Kontan': ['kontan'], 'Liputan6': ['liputan6'], 'Tribun': ['tribun'],
    'CNN': ['cnn'], 'BBC': ['bbc'], 'Reuters': ['reuters'],
    'Bloomberg': ['bloomberg'], 'TechCrunch': ['techcrunch'],
    'The Verge': ['theverge'], 'Sindo': ['sindonews'], 'Okezone': ['okezone'],
    'Espos': ['espos'], 'Selular': ['selular'], 'IndoTelko': ['indotelko'],
    'Indotelko': ['indotelko'], 'Pranala': ['pranala'], 'Tek.id': ['tek.id'],
    'PPC Land': ['ppc.land'], 'Marketing Interactive': ['marketing-interactive'],
    'Jawawa': ['jawawa'], 'BeritaSatu': ['beritasatu'],
    'Media Indonesia': ['mediaindonesia'], 'Jawa Pos': ['jawapos'],
    'IDN Times': ['idntimes'], 'Kumparan': ['kumparan'],
    'Warta Ekonomi': ['wartaekonomi'], 'The Jakarta Post': ['thejakartapost'],
    'Nikkei': ['nikkei'], 'Forbes': ['forbes'],
    'Business Insider': ['businessinsider'], 'Semafor': ['semafor'],
    'Wired': ['wired'], 'Engadget': ['engadget'],
    'Search Engine Land': ['searchengineland'],
}
# pemilik data: disebut tanpa media pelapor = peringatan, bukan gagal
PEMILIK_DATA = {'APJII': ['apjii'], 'Sensor Tower': ['sensortower'],
                'Jakpat': ['jakpat'], 'Similarweb': ['similarweb'],
                'StatCounter': ['statcounter'], 'DataReportal': ['datareportal'],
                'We Are Social': ['wearesocial', 'datareportal'],
                'Meltwater': ['meltwater', 'datareportal'], 'GWI': ['gwi', 'datareportal'],
                'BPS': ['bps.go.id'], 'Bank Indonesia': ['bi.go.id'],
                'OJK': ['ojk.go.id'], 'PANDI': ['pandi'],
                'Ookla': ['ookla', 'speedtest'], 'W3Techs': ['w3techs'],
                'Statista': ['statista', 'datareportal']}
# hub sindikasi: nama asal boleh, asal anchor menyebut hub-nya ("via Jawawa")
SINDIKASI = {'jawawa.id': ['ANTARA', 'CNBC', 'Reuters']}
VERBS = r'(?:melaporkan|dilaporkan|memberitakan|diberitakan|mengutip|dikutip|reported|reports|reporting)'


def cek_html(content, label, meta=None):
    gagal, peringatan = [], []
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', content, re.S | re.I):
        href = html.unescape(m.group(1))
        anchor = html.unescape(re.sub('<[^>]+>', '', m.group(2))).strip()
        if 'garuda.website' in href:
            continue
        domain = urlparse(href).netloc.lower()
        # konteks: hanya kalimat yang sama (sejak titik terakhir sebelum tautan)
        ctx = html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', content[max(0, m.start()-400):m.start()])))
        kalimat = ctx.rsplit('. ', 1)[-1]
        sent = kalimat + ' ' + anchor
        for name, subs in MEDIA.items():
            if any(s in domain for s in subs):
                continue
            pat = (r'\b' + re.escape(name) + r'\b[^.]{0,40}\b' + VERBS + r'\b'
                   r'|\b' + VERBS + r'\b[^.]{0,30}\b' + re.escape(name) + r'\b'
                   r'|\b(?:menurut|kata|according to)\s+' + re.escape(name) + r'\b'
                   r'|\bvia\s+' + re.escape(name) + r'\b')
            exact = anchor.strip().lower() == name.lower()
            if not (re.search(pat, sent, re.I) or exact):
                continue
            # rantai eksplisit: media pengutip disebut di luar anchor dan
            # anchor-nya menamai dokumen yang ditaut ("dikutip Databoks,
            # dalam <a>laporan Digital 2027</a>") — bukan atribusi salah.
            if name.lower() not in anchor.lower() and re.search(r'\b(laporan|report)\b', anchor, re.I):
                continue
            # sindikasi sah hanya bila anchor menyebut hub-nya
            hub = next((h for h, names in SINDIKASI.items()
                        if h in domain and name in names), None)
            if hub and re.search(r'via\s+Jawawa', anchor, re.I):
                continue
            if hub:
                gagal.append(f"{label}: '{name}' menaut ke {domain} (sindikasi) "
                             f"tanpa 'via Jawawa' di anchor {anchor!r}")
            else:
                gagal.append(f"{label}: '{name}' disebut pelapor tetapi tautan ke "
                             f"{domain} — anchor {anchor!r} href {href}")
        for name, odoms in PEMILIK_DATA.items():
            if re.search(r'\b' + re.escape(name) + r'\b', anchor) and not any(d in domain for d in odoms):
                # sudah menyebut media pelapor di anchor/kalimat? lolos
                if any(re.search(r'\b' + re.escape(mn) + r'\b', sent) and any(s in domain for s in subs)
                       for mn, subs in MEDIA.items()):
                    continue
                if 'via' in anchor.lower() or 'dilaporkan' in sent.lower() or 'reported' in sent.lower() or 'bersama' in anchor.lower() or 'digital 202' in anchor.lower() or re.search(r'^[A-Z]{2,}(,| dan| and)', anchor):
                    continue
                peringatan.append(f"{label}: pemilik data '{name}' di anchor, tautan ke {domain} "
                                  f"tanpa menyebut media pelapor — anchor {anchor!r}")
    if meta:
        src = meta.get('_gstat_source', '') or ''
        surl = meta.get('_gstat_source_url', '') or ''
        if src and surl:
            domain = urlparse(surl).netloc.lower()
            for name, subs in MEDIA.items():
                if re.search(r'\bvia\s+' + re.escape(name) + r'\b', src, re.I) \
                        and not any(s in domain for s in subs):
                    gagal.append(f"{label}: meta sumber 'via {name}' tetapi source_url ke {domain} — {src!r}")
    return gagal, peringatan


def main(argv):
    gagal, peringatan = [], []
    if argv and argv[0] == '--semua-json':
        items = json.loads(pathlib.Path(argv[1]).read_text())
        for x in items:
            g, p = cek_html(x['content']['rendered'], x['slug'], x.get('meta'))
            gagal += g; peringatan += p
        print(f"diperiksa {len(items)} halaman")
    else:
        for f in argv:
            g, p = cek_html(pathlib.Path(f).read_text(), f)
            gagal += g; peringatan += p
    for p in peringatan:
        print('PERINGATAN:', p)
    for g in gagal:
        print('GAGAL:', g)
    print(f"hasil: {len(gagal)} gagal, {len(peringatan)} peringatan")
    return 1 if gagal else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
