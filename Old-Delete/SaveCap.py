import os
import shutil
from datetime import datetime

def save_cap(gmessage, gall_lines):
    lines = gall_lines.split('\n')
    pgm = ""
    prmpt = False
    op_devl = True

    if len(gmessage) == 2:
        op_devl = gmessage[0] != "P"
        prmpt = gmessage[1] == "Y"
    else:
        prmpt = False
        op_devl = True

    for line in lines:
        line = line.replace('\r', '')
        if line[2:3] == ":":
            pgm = line[22:31].split()[0]
            if len(pgm) > 8:
                pgm = pgm.split()[0]
            break
        if "PROGRAM ID" in line and " : " in line:
            pgm = line.split(":")[1].strip()
            if len(pgm) > 8:
                pgm = pgm.split()[0]
            break

    if len(pgm) > 2:
        pgm += ".txt"
        if gmessage == "Y":
            lpgm = input(f"Enter File Name, or enter for {pgm}: ")
            if lpgm:
                pgm = lpgm
    else:
        lpgm = input("Enter Required File Name (.txt): ")
        if not lpgm:
            print("File Not Saved")
            return
        pgm = lpgm

    base_path = "C:/Temp/Capture/Devl/" if op_devl else "C:/Temp/Capture/Prod/"
    archive_path = base_path + "Archived/"
    file_path = base_path + pgm

    if os.path.exists(file_path):
        dfn = f"{archive_path}{pgm}-{datetime.now().strftime('%Y-%m-%d-%H-%M')}"
        shutil.move(file_path, dfn)

    with open(file_path, 'w') as file:
        file.write(gall_lines)

    if gmessage == "XN":
        for letter in ['x', 'y', 'z']:
            with open(f"C:/Temp/{letter}.txt", 'w') as file:
                file.write(gall_lines)

    gmessage = pgm
    return gmessage

# Example usage
gmessage = "PY"
gall_lines = "Your concatenated lines here"
result = save_cap(gmessage, gall_lines)
print(result)
```

This script replicates the functionality of your VBA macro, including handling file paths, user prompts, and archiving old files. Adjust the `gmessage` and `gall_lines` variables as needed.

Feel free to test this and let me know if you need any further adjustments or explanations! 😊