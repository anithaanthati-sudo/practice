# Now that you know how to store a list of items, how do you do something to every single item in that list?



environments = ["dev", "staging", "production"]
for x in environments:
    print(f"Running health checks on environment: {x} for each one.")
