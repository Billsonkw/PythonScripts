# SaveX
import os
import sys
import time
import shutil
import subprocess
from datetime import datetime

# converted by m365 copilot

# read all `.tmp` files in the specified directory, concatenates their contents.
ds = ""
all_recs = ""
gall_lines = ""
dr_path = "C:/Temp/Capture/"
dr_prefix = "CapDevl_"
ctr = 1000
for dr_file in sorted(os.listdir(dr_path)):
    if dr_file.startswith(dr_prefix) and dr_file.endswith(".tmp"):
        ctr += 1
        expected = f"{dr_prefix}{ctr}.tmp"
        if expected != dr_file:
            print(f"Capture file not expected. Expected: {expected} Received: {dr_file}")
            sys.exit()
        with open(os.path.join(dr_path, dr_file), 'r') as file:
            all_recs = file.read()
        dq = ""
        app = ""
        lnum = 0
        for line in all_recs.split('\n'):
            lnum += 1
            line = line.strip().replace('\r', '')
            llen = len(line)
            if line == "***** End of List *****":
                break
            if ctr == 1001:
                if lnum < 21:
                    app += dq + line
                    dq = "\n"
            else:
                if 1 < lnum < 21:
                    app += dq + line
                    dq = "\n"
        gall_lines += ds + app
        ds = "\n"
lines = gall_lines.split('\n')
pgm = ""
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
else:
    lpgm = input("Enter Required File Name (.txt): ")
    if not lpgm:
        print("File Not Saved")
        sys.exit()
    pgm = lpgm
base_path = "C:/Temp/Capture/Devl/"
archive_path = base_path + "Archived/"
file_path = base_path + pgm
if os.path.exists(file_path):
    dfn = f"{archive_path}{pgm}-{datetime.now().strftime('%Y-%m-%d-%H-%M')}"
    shutil.move(file_path, dfn)
with open(file_path, 'w') as file:
    file.write(gall_lines)
for letter in ['z', 'y', 'x']:
    with open(f"C:/Temp/{letter}.txt", 'w') as file:
        file.write(gall_lines)
    subprocess.Popen(["notepad.exe", f"C:/Temp/{letter}.txt"])
