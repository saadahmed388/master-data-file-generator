from pathlib import Path
import chardet
import pandas as pd

def get_file_encoding(file: Path):
    with open(file, 'rb') as f:
        data = f.read()
        enc = chardet.detect(data)['encoding']
        return enc

file_path = Path("Maintenance contract＠202601-08_Chugoku.csv")   

with open(file_path, "r") as f:
    str(f.name)
    enc = get_file_encoding(f)
    print(f"{str(f.name)} file is encoded in {enc}")
    df = pd.read_csv(f, encoding = enc, dtype = str)
    print(df.head())
    