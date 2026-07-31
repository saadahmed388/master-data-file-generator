import re
from pathlib import Path

filepath = Path('C:\Python Projects\Master Data File Generator\Raw Data\MFTBCFFR-5456')
for f in filepath.iterdir():
    if re.search("SVC_CCRM", str(f.name)):
        with open(f, encoding="cp932", errors="replace") as src, open("output.txt", "w", encoding="cp932") as dest:
            for line in src:
                clean = line.encode("cp932", errors="replace").decode("cp932")
                dest.write(clean)