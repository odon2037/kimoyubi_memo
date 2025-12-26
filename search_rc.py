
import os

def search_strings():
    rc_path = r"c:\Users\uname\Documents\13_odon_soft\sakura\sakura_core\sakura_rc.rc"
    encodings = ['utf-8', 'utf-16', 'cp932']
    
    target_strings = ["開発版", "32bit", "サクラエディタ", "Development"]
    
    for enc in encodings:
        print(f"Trying encoding: {enc}")
        try:
            with open(rc_path, 'r', encoding=enc) as f:
                for i, line in enumerate(f):
                    for target in target_strings:
                        if target in line:
                            print(f"Found '{target}' at line {i+1}: {line.strip()}")
            print("Finished reading file.")
            break # Stop if successful
        except UnicodeDecodeError:
            print(f"Failed to decode with {enc}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    search_strings()
