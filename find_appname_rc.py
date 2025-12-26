
import os

def find_str_appname():
    path = r"c:\Users\uname\Documents\13_odon_soft\sakura\sakura_core\sakura_rc.rc"
    encodings = ['utf-16', 'utf-8', 'cp932']
    
    for enc in encodings:
        try:
            with open(path, 'r', encoding=enc) as f:
                lines = f.readlines()
                for i, line in enumerate(lines):
                    if "STR_GSTR_APPNAME" in line:
                        print(f"{i+1}: {line.strip()}")
            break
        except:
            continue

if __name__ == "__main__":
    find_str_appname()
