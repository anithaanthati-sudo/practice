import os
import sys

sys_path = os.getenv("PATH")
print(len(sys_path))


if len(sys.argv) > 1:
    env = sys.argv[1]
    print(f"Deploying to target environment: {env}")
else:
    print("No environment argument provided!")
    sys.exit(1)
    