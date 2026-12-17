# s00: lossless extraction of every cell of jspreadsheet_3.xlsx directly from the OOXML (no spreadsheet library interpretation).
# Usage: python3 -I s00_raw_cells.py <xlsx> <out_tsv>
import sys, zipfile, hashlib, re, xml.etree.ElementTree as ET
from collections import Counter
src, out = sys.argv[1], sys.argv[2]
raw = open(src,'rb').read()
print("sha256_xlsx", hashlib.sha256(raw).hexdigest(), "bytes", len(raw))
z = zipfile.ZipFile(src)
for i in z.infolist():
    print("zip_member", i.filename, i.file_size, "crc", format(i.CRC,'08x'))
NS = {'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
x = z.read('xl/worksheets/sheet1.xml')
print("sha256_sheet1_xml", hashlib.sha256(x).hexdigest())
root = ET.fromstring(x)
print("dimension", root.find('m:dimension',NS).get('ref'))
rows = root.find('m:sheetData',NS).findall('m:row',NS)
print("row_elements", len(rows))
ty = Counter(); cols = Counter(); attrs = Counter(); n=0
with open(out,'w',encoding='utf-8') as f:
    f.write("row\tcol\ttype\tstyle\tf\tv\n")
    for r in rows:
        for c in r.findall('m:c',NS):
            ref = c.get('r'); col = re.match(r'[A-Z]+',ref).group(); rr = ref[len(col):]
            assert rr == r.get('r'), ref
            v = c.find('m:v',NS); fm = c.find('m:f',NS); isel = c.find('m:is',NS)
            vt = v.text if v is not None else ''
            if isel is not None: vt = ''.join(t.text or '' for t in isel.iter('{%s}t'%NS['m']))
            t = c.get('t','n'); ty[t]+=1; cols[col]+=1
            for a in c.attrib: attrs[a]+=1
            f.write(f"{rr}\t{col}\t{t}\t{c.get('s','')}\t{'' if fm is None else (fm.text or '')}\t{vt}\n"); n+=1
print("cells", n)
print("cell_types", dict(sorted(ty.items())))
print("cells_per_column", dict(sorted(cols.items())))
print("cell_attributes", dict(sorted(attrs.items())))
