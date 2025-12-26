
import os

def search_32bit():
    root_dir = r"c:\Users\uname\Documents\13_odon_soft\sakura\sakura_core"
    encodings = ['utf-8', 'utf-16', 'cp932']
    
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            if not filename.endswith(('.cpp', '.h', '.rc', '.c')):
                continue
            path = os.path.join(dirpath, filename)
            found = False
            for enc in encodings:
                try:
                    with open(path, 'r', encoding=enc) as f:
                        for i, line in enumerate(f):
                            if "32bit" in line:
                                print(f"Found '32bit' in {filename}:{i+1}: {line.strip()}")
                                found = True
                    if found:
                        break
                except:
                    continue

if __name__ == "__main__":
    search_32bit()
