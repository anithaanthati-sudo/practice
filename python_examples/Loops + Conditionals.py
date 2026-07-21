"""
Let's simulate checking memory usage across a cluster of servers:

Create a list called memory_usages = [45, 88, 62, 95, 30].

Write a for loop to inspect each usage value in memory_usages.

Inside the loop, check:

If the usage is greater than 80, print: f"CRITICAL: Memory at {usage}%!"

else, print: f"OK: Memory at {usage}%."
"""

memory_usages = [45, 88, 62, 95, 30]
for x in memory_usages:
    if x > 80:
        print(f"CRITICAL: Memory at {x}%!")
    else:
        print(f"OK: Memory at {x}%.")