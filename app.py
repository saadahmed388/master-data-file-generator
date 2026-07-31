from pathlib import Path
import pandas as pd
import regex as re
import chardet as chdt

#0,1,2,22,23,24,26,28,36
#0,1,2,22,27,36 HB
#0,1,2,22,27,28,36 LB

BASE_DIR = Path(__file__).resolve().parent
filespath =  BASE_DIR / "Raw Data"
proc_file_path = BASE_DIR / "Processed Data"
proc_file_path.mkdir(parents=True, exist_ok=True)
proc_raw_file_path = BASE_DIR / "Processed Raw Data"
proc_raw_file_path.mkdir(parents=True, exist_ok=True)

def swap_cols(df):
    cols = [i for i in range(19)]
    cols[0] = 1
    cols[1] = 0
    swapped_df = df.iloc[:,cols]
    return swapped_df


def get_file_encoding(file: Path):
    with open(file, 'rb') as f:
        data = f.read()
        enc = chdt.detect(data)['encoding']
        return enc

def generate_files(file: Path):
    print(f"Processing for folder : {file.name}")
    proc_file_name = file.stem + "_processed"
    proc_raw_file_name = file.name
    processed_file_path = Path(proc_file_path/proc_file_name)
    processed_file_path.mkdir(parents=True, exist_ok=True)
    processed_raw_file_path = Path(proc_raw_file_path/proc_raw_file_name)
    processed_raw_file_path.mkdir(parents=True, exist_ok=True)

    ##################################### NV Master Update files #####################################
    for f in file.iterdir():
        if re.search("TCH01", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding=enc) as csv_file:
                with open(processed_file_path/"TCH01.txt", "w", encoding="utf-8") as txt_file:
                    for line in csv_file:
                        txt_file.write(line)

        if re.search("TCH02", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding=enc) as csv_file:
                with open(processed_file_path/"IFNV024.TXT", "w", encoding="utf-8") as txt_file:
                    for line in csv_file:
                        line = line.strip()
                        txt_file.write(f"{line}\n")

        if re.search("PC_CHAS_00_041", str(f.name)):
            print(str(f.name))
            if f.suffix == '.csv':
                enc = get_file_encoding(f)
                print(f"{str(f.name)} file is encoded in {enc}")
                with open(f, "r", encoding=enc) as csv_file:
                    with open(processed_file_path/"PC_CHASSIS_SPEC_DATA.txt", "w", encoding="shift_jis") as txt_file:
                        for line in csv_file:
                            line = line.strip()
                            txt_file.write(f"{line}\n")
            elif f.suffix == '.xlsx':
                file_df = pd.read_excel(f, dtype=str)
                file_df.columns = [col.replace("'", "") for col in file_df.columns]
                file_df.to_csv(processed_file_path/"PC_CHASSIS_SPEC_DATA.txt", index = False, encoding="cp932")


        if re.search("PC_MCS_00_031", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding=enc) as csv_file:
                with open(processed_file_path/"PC_ModelCode_BodyType.txt", "w", encoding="utf-8") as txt_file:
                    for line in csv_file:
                        line = line.strip()
                        txt_file.write(f'{line}\n')

        if re.search("PC_PC1I_00_033.*Tree.*", str(f.name)):
            print(str(f.name))
            file_df = pd.read_excel(f, sheet_name = 'Catalog tree', dtype=str)
            dyn_cols = input("Enter the dynamic col number for Tree file (give comma): ").split(',')
            dyn_cols = pd.to_numeric(dyn_cols, errors = 'coerce').astype(int)
            file_df_selected_cols = file_df.iloc[:, dyn_cols]
            print(len(file_df_selected_cols))
            file_df_selected_cols.to_csv(processed_file_path/"PC_PC1T_033.txt", index = False ,header= False)

        if re.search("PC_OPTN_060", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            file_df = pd.read_excel(f, dtype=str)
            file_df_selected_cols = file_df.iloc[:, [2,0,1]]
            file_df_selected_cols.columns = ["Product Code","Option Code ","Option Name"]
            file_df_selected_cols.to_csv(processed_file_path/"PC_OPTN_060.txt", index = False ,header= True, quoting=1)
        
        if re.search("PC_OPTCAT_063", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            file_df = pd.read_excel(f, dtype=str)
            file_df_selected_cols = file_df.iloc[:, [4,0,1,2,3]]
            file_df_selected_cols.to_csv(processed_file_path/"PC_OPTCAT_063.csv", index = False ,header= True, encoding='utf-8-sig')

        if re.search("PC_OPTWE_065", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            file_df = pd.read_excel(f, dtype=str)
            file_df.to_csv(processed_file_path/"PC_OPTWE_065.CSV", index = False ,header= True)

        if re.search("TCE07", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding=enc) as csv_file:
                with open(processed_file_path/"PC_CMM_069.txt", "w", encoding="utf-8") as txt_file:
                    for line in csv_file:
                        txt_file.write(line)

        if re.search("WDWH041", str(f.name)):
            print(str(f.name))
            if f.suffix == '.csv':
                enc = get_file_encoding(f)
                print(f"{str(f.name)} file is encoded in {enc}")
                with open(f, "r", encoding=enc) as csv_file:
                    with open(processed_file_path/"WDWH072.txt", "w", encoding="utf-8") as txt_file:
                        new_line = '"Model_Code","M_Body","MC","Cost_Price","SC_List_Price","FDP_List_Price","Operation Cost"\n'
                        print("Header replaced with :", new_line)
                        txt_file.write(new_line)
                        for line in csv_file:
                            if re.search("Model Code", line):
                                continue
                            mod_line = line.replace(',', '","')
                            mod_line = mod_line.strip()
                            txt_file.write(f'"{mod_line}"\n') 
            elif f.suffix == '.xlsx':
                    file_df = pd.read_excel(f, dtype=str)
                    file_df.columns = ["Model_Code","M_Body","MC","Cost_Price","SC_List_Price","FDP_List_Price","Operation Cost"]
                    file_df.to_csv(processed_file_path/"WDWH072.txt", index = False, encoding="utf-8", quoting=1) 

        if re.search("WDWH042", str(f.name)):
            if f.suffix == '.csv':
                enc = get_file_encoding(f)
                print(f"{str(f.name)} file is encoded in {enc}")
                with open(f, "r", encoding=enc) as csv_file:
                    with open(processed_file_path/"IFNV056.TXT", "w", encoding="utf-8") as txt_file:
                        new_line = '"Product Code","Model Code","MC","Option Code","Cost Price","SC List Price","FDP List Price","Operation Cost"\n'
                        print("Header replaced with :", new_line)
                        txt_file.write(new_line)
                        for line in csv_file:
                            if re.search("Product Code", line):
                                continue
                            mod_line = line.replace(',', '","')
                            mod_line = mod_line.strip()
                            txt_file.write(f'"{mod_line}"\n')
            elif f.suffix == '.xlsx':
                    file_df = pd.read_excel(f, dtype=str)
                    file_df.columns = ["Product Code","Model Code","MC","Option Code","Cost Price","SC List Price","FDP List Price","Operation Cost"]
                    file_df.to_csv(processed_file_path/"IFNV056.TXT", index = False, encoding="utf-8", quoting=1)       

        if re.search("WDWH043", str(f.name)):
            if f.suffix == '.csv':
                enc = get_file_encoding(f)
                print(f"{str(f.name)} file is encoded in {enc}")
                with open(f, "r", encoding=enc) as csv_file:
                    with open(processed_file_path/"IFNV058.TXT", "w", encoding="utf-8") as txt_file:
                        new_line = '"product_code","model_code","mc","m_body","color_code","Operation Cost","Cost Price","List Price SC","List Price FDP"\n'
                        print("Header replaced with :", new_line)
                        txt_file.write(new_line)
                        for line in csv_file:
                            if re.search("Product Code", line):
                                continue
                            mod_line = line.replace(',', '","')
                            mod_line = mod_line.strip()
                            txt_file.write(f'"{mod_line}"\n') 
            elif f.suffix == '.xlsx':
                file_df = pd.read_excel(f, dtype=str)
                file_df.columns = ["product_code","model_code","mc","m_body","color_code","Operation Cost","Cost Price","List Price SC","List Price FDP"]
                file_df.to_csv(processed_file_path/"IFNV058.TXT", index = False, encoding="utf-8", quoting=1)       
              

        if re.search("NV_SBODY_130", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding=enc) as csv_file:
                with open(processed_file_path/"SBody_Master.txt", "w", encoding="utf-8") as txt_file:
                    for line in csv_file:
                        line = line.strip()
                        txt_file.write(f"{line}\n")

        if re.search("NV_SBODY_PRI_131", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding=enc) as csv_file:
                with open(processed_file_path/"NV_SBODY_PRI_131.txt", "w", encoding="ansi") as txt_file:
                    for line in csv_file:
                        line = line.strip()
                        txt_file.write(f"{line}\n")
        
        if re.search("PC_CNME_00_070", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding='shift-jis') as csv_file:
                with open(processed_file_path/"PC_CNME_070_LKP_E.txt", "w", encoding="utf-8") as txt_file:
                    txt_file.write("製品コード,外色記号,外色名称\n")
                    for line in csv_file:
                        line = line.strip()
                        txt_file.write(f"{line}\n")

        
        def sanitize_for_cp932(text: str) -> str:
            return text.encode("cp932", errors="replace").decode("cp932")


        if (re.search("SVC_CCRM", str(f.name)) or re.search("SVC_COSTCM", str(f.name))):
            enc = get_file_encoding(f)
            print(f"{f.name} file is encoded in {enc}")

            with open(f, "r", encoding="cp932", errors="replace") as csv_file, \
                open(processed_file_path / "SVC_CCRM.txt", "w", encoding="cp932") as txt_file:

                for line in csv_file:
                    clean_line = sanitize_for_cp932(line)
                    txt_file.write(clean_line)
        
        if (re.search("SVC_BRM", str(f.name)) or re.search("SVC_BILLRT", str(f.name))):
            enc = get_file_encoding(f)
            print(f"{f.name} file is encoded in {enc}")

            with open(f, "r", encoding="cp932", errors="replace") as csv_file, \
                open(processed_file_path / "SVC_BRM.txt", "w", encoding="cp932") as txt_file:

                for line in csv_file:
                    clean_line = sanitize_for_cp932(line)
                    txt_file.write(clean_line)

        if (re.search("SVC_LUBR_00_209", str(f.name))):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            with open(f, "r", encoding=enc) as csv_file:
                with open(processed_file_path/"SVC_Lubricant_Master.txt", "w", encoding="cp932") as txt_file:
                    for line in csv_file:
                        line = line.strip()
                        txt_file.write(f"{line}\n")

        if (re.search("Lubricant Price Master", str(f.name))):
            enc = get_file_encoding(f)
            print(f"{f.name} file is encoded in {enc}")

            with open(f, "r", encoding="utf-8", errors="replace") as csv_file, \
                open(processed_file_path / "PT_PRI_GEN_185.txt", "w", encoding="utf-8") as txt_file:
                txt_file.write("MATERIAL_NUMBER,LIST_PRICE,LP_VALID_FROM,LP_VALID_TO,DEALER_NET_PRICE,DN_VALID_FROM,DN_VALID_TO,CURRENCY,PRICE_UNIT\n")
                for i, line in enumerate(csv_file):
                    if i==0: continue
                    txt_file.write(line)

        if (re.search("Discount Master", str(f.name))):
            enc = get_file_encoding(f)
            print(f"{f.name} file is encoded in {enc}")

            with open(f, "r", encoding="utf-8", errors="replace") as csv_file, \
                open(processed_file_path / "SVC_DISC_202_4.txt", "w", encoding="shift_jis") as txt_file:
                for i, line in enumerate(csv_file):                    
                    if i==0: txt_file.write(f"{line}")
                    else: 
                        new_line = line.rstrip() + "2099/12/31"
                        txt_file.write(new_line + "\n")

        # ##################################### Maintenance Contract Files #####################################

        if re.search("Maintenance.*Okayama", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Okayama"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        if re.search("Maintenance.*Aomori", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Aomori"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        if re.search("Maintenance.*Hakodate", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Hakodate"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        if re.search("Maintenance.*Iwate", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Iwate"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        if re.search("Maintenance.*Shikoku", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Shikoku"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        if re.search("Maintenance.*Okinawa", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Okinawa"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        if re.search("Maintenance.*Wakayama", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Wakayama"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        if re.search("Maintenance.*Chugoku", str(f.name)):
            enc = get_file_encoding(f)
            print(f"{str(f.name)} file is encoded in {enc}")
            df = pd.read_csv(f, encoding = 'cp932', dtype = str)
            df = swap_cols(df)
            folder_path = processed_file_path/"Chugoku"
            folder_path.mkdir(parents = True, exist_ok = True)
            df.to_csv(folder_path/"SVC_MNTCON_203.txt", index = False, encoding = 'cp932')

        f.rename(processed_raw_file_path/f.name)                        

for file in filespath.iterdir():
    generate_files(file)

