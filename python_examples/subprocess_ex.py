import subprocess

# Run a simple shell command
result = subprocess.run(["uptime"],capture_output=True ,text=True )

# Print the command's stdout (standard output)
#print("System Uptime:")
print(result.stdout)

#print(result)
#print(result.stderr)

