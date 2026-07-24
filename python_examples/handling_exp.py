import subprocess

try:
    # Intentionally running a command with invalid flags or non-existent command
    subprocess.run(["ls", "/non_existent_folder"], check=True, capture_output=True, text=True)
except subprocess.CalledProcessError as err:
    print(f"⚠️ Caught failure in Python! Exit code: {err.returncode}")