import subprocess

result = subprocess.run(["ls","/fake_folder_123"], capture_output = True,text= True)

if result.returncode == 0:
    print(f"Folder contents:\n {result.stdout}")
else:
    print(f"Failed to list folder! Error: {result.stderr.strip()}")