
import os

def read_rc_lines():
    path = r"c:\Users\uname\Documents\13_odon_soft\sakura\sakura_core\sakura_rc.rc"
    encodings = ['utf-16', 'utf-8', 'cp932']
    
    for enc in encodings:
        try:
            with open(path, 'r', encoding=enc) as f:
                print(f"Read success with {enc}")
                for i in range(100):
                    line = f.readline()
                    if not line: break
                    if "APPNAME" in line:
                        print(f"{i+1}: {line.strip()}")
            break
        except Exception as e:
            # print(f"Failed {enc}: {e}")
            continue

if __name__ == "__main__":
    read_rc_lines()
