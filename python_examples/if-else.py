

disk_usage = 92.0
max_allowed = 90.0

if disk_usage > max_allowed:
    print(f"CRITICAL: Disk usage is at {disk_usage}%, exceeding the {max_allowed}% limit!")
else: 
    print("Disk usage is normal")