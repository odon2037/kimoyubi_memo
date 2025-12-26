
import os

def read_rc_head():
    path = r"c:\Users\uname\Documents\13_odon_soft\sakura\sakura_core\sakura_rc.rc"
    encodings = ['utf-16', 'utf-8', 'cp932']
    
    for enc in encodings:
        try:
            with open(path, 'r', encoding=enc) as f:
                for i in range(20):
                    print(f.readline().strip())
            break
        except Exception as e:
            continue

if __name__ == "__main__":
    read_rc_head()
