"""Shared helpers.  Reads ONLY the 30 files under short2/inputs."""
import datetime, gzip, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
INP = os.path.join(ROOT, "inputs"); OUT = os.path.join(ROOT, "outputs")
DUP = os.path.join(INP, "mapping", "duplicates")
XLSX = os.path.join(INP, "analysis_scripts", "raw", "jspreadsheet.xlsx")

_TEXT = None
def texts():
    """{relative path: list of lines} for the 29 mapping/duplicates files (.gz decompressed)."""
    global _TEXT
    if _TEXT is None:
        _TEXT = {}
        for dp, _, fs in os.walk(DUP):
            for f in sorted(fs):
                fp = os.path.join(dp, f); rel = os.path.relpath(fp, INP)
                data = gzip.open(fp).read() if f.endswith(".gz") else open(fp, "rb").read()
                _TEXT[rel] = data.decode("utf-8", "replace").split("\n")
    return _TEXT

def cite(quote, prefer=None):
    """Find an exact substring in the 29 files. Returns dict(file, line, n_hits) or None."""
    hits = []
    order = sorted(texts(), key=lambda p: (0 if prefer and p.endswith(prefer) else 1, p))
    for p in order:
        for i, l in enumerate(texts()[p], 1):
            if quote in l:
                hits.append((p, i))
    if not hits:
        return None
    return dict(file=hits[0][0], line=hits[0][1], n_hits=len(hits), quote=quote)

def load_rows():
    """Parse the raw xlsx exactly as stored. Returns list of dicts sorted by date."""
    import openpyxl, warnings
    warnings.simplefilter("ignore")
    ws = openpyxl.load_workbook(XLSX).active
    rows = []
    for i, r in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
        d = r[1]
        if isinstance(d, str):
            d = datetime.datetime.strptime(d.strip(), "%d/%m/%Y")
        v = [int(str(c).strip()) for c in (r[0],) + tuple(r[2:9])]
        rows.append(dict(xlsx_row=i, id=v[0], date=d.date(), x=tuple(v[1:7]), C=v[7]))
    rows.sort(key=lambda o: o["date"])
    return rows

def pdate(s):
    return datetime.datetime.strptime(s, "%d.%m.%Y").date()
