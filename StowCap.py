import os
import time

# converted by m365 copilot

def get_cap():
# This script reads all `.tmp` files in the specified directory, concatenates their contents.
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
                return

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
                    gall_lines += ds + app
                    return gall_lines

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

    return gall_lines

# Main

result = get_cap()
print (result)
time.sleep(5)
