"""
# First, let's create a dummy log file to test with:
with open("servers.log", "w") as f:
    f.write("INFO: Server started successfully\n")
    f.write("WARNING: High CPU load\n")
    f.write("ERROR: Failed to connect to database\n")

# --- YOUR TASK STARTS HERE ---
# 1. Open "server.log" in read mode ("r") using 'with open(...) as log_file:'
# 2. Loop over each line in log_file.
# 3. If "ERROR" is inside the line (Hint: use `if "ERROR" in line:`), print: f"FOUND ISSUE: {line.strip()}"
"""

with open("servers.log","r") as log_file:
    for line in log_file:
        if "ERROR" in line:
            print(f"FOUND ISSUE: {line.strip()}")
        elif "WARNING" in line:
            print(f"FOUND ISSUE: {line.strip()}")
        else:
            print(f"FOUND ISSUE: {line.strip()}")



            