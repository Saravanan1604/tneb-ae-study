"""Split the two full books into parts under 5 MB each (for uploading to an AI chat).
Usage: python3 tools/tnpsc/split_parts.py   (run from the repo root; writes tnpsc/parts/)"""
import io, os, re, glob
from pypdf import PdfReader, PdfWriter

LIMIT = int(4.8 * 1024 * 1024)
BOOKS = [('tnpsc/TNPSC-AE-EEE-Full-Book.pdf', 'Technical'), ('tnpsc/TNPSC-AE-Paper1-Full-Book.pdf', 'NonTechnical')]
OUT = 'tnpsc/parts'

def size(r, a, b):
    w = PdfWriter()
    for i in range(a, b): w.add_page(r.pages[i])
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    buf = io.BytesIO(); w.write(buf); return buf.getbuffer().nbytes, w

os.makedirs(OUT, exist_ok=True)
for f in glob.glob(f'{OUT}/*.pdf'): os.remove(f)
for book, tag in BOOKS:
    r = PdfReader(book)
    units = [(o.title, r.get_destination_page_number(o)) for o in r.outline if not isinstance(o, list)]
    units = [(t, s, (units[i + 1][1] if i + 1 < len(units) else len(r.pages))) for i, (t, s) in enumerate(units)]
    n = 0
    for title, s, e in units:
        short = re.sub(r'[^A-Za-z0-9]+', '-', re.sub(r'[^\x00-\x7f]', '', title.split('·')[-1].split(':')[-1])).strip('-')[:30]
        unum = re.search(r'\d+', title).group()
        a, k = s, 0
        while a < e:
            b = e
            if size(r, a, e)[0] > LIMIT:   # largest end page that still fits
                lo, hi = a + 1, e - 1
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    if size(r, a, mid)[0] <= LIMIT: lo = mid
                    else: hi = mid - 1
                b = lo
            k += 1; n += 1
            sz, w = size(r, a, b)
            name = f'{OUT}/TNPSC-AE-{tag}-P{n:02d}-U{int(unum):02d}-{short}' + (f'-part{k}' if (k > 1 or b < e) else '') + '.pdf'
            w.add_metadata({'/Title': f'{tag} · {title} · pages {a + 1}–{b} of the full book'})
            with open(name, 'wb') as fh: w.write(fh)
            print(f'{os.path.basename(name)}  pages {a + 1}-{b}  {sz / 1048576:.1f} MB')
            a = b
