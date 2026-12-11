"""Split one PDF into parts under 4.8 MB. Usage: python3 tools/tnpsc/split_pdf.py IN.pdf OUT_PREFIX  -> OUT_PREFIX-part1.pdf ..."""
import io, sys
from pypdf import PdfReader, PdfWriter
LIMIT = 4_800_000   # bytes, so every part is under 5 MB

def size(r, a, b):
    w = PdfWriter()
    for i in range(a, b): w.add_page(r.pages[i])
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    buf = io.BytesIO(); w.write(buf); return buf.getbuffer().nbytes, w

r = PdfReader(sys.argv[1]); e = len(r.pages); a = k = 0
while a < e:
    lo, hi = a + 1, e
    while lo < hi:                       # largest end page that still fits
        mid = (lo + hi + 1) // 2
        if size(r, a, mid)[0] <= LIMIT: lo = mid
        else: hi = mid - 1
    k += 1; sz, w = size(r, a, lo)
    w.add_metadata({'/Title': f'{sys.argv[2].split("/")[-1]} · part {k} · pages {a + 1}–{lo} of {e}'})
    with open(f'{sys.argv[2]}-part{k}.pdf', 'wb') as fh: w.write(fh)
    print(f'part{k}: pages {a + 1}-{lo}, {sz / 1e6:.1f} MB'); a = lo
