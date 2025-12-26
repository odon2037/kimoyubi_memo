
import os

def search_rc2():
    path = r"c:\Users\uname\Documents\13_odon_soft\sakura\sakura_core\sakura_rc.rc2"
    encodings = ['utf-8', 'utf-16', 'cp932']
    
    for enc in encodings:
        try:
            with open(path, 'r', encoding=enc) as f:
                content = f.read()
                print(f"Read success with {enc}")
                if "サクラエディタ" in content or "Development" in content or "32bit" in content:
                    print(content)
                else:
                    print("Keywords not found in rc2")
                break
        except:
            continue

if __name__ == "__main__":
    search_rc2()
