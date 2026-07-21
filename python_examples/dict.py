"""
Let's create a dictionary for a database container:

Create a dictionary named container with three keys:

"name" set to "db-mysql"

"image" set to "mysql:8.0"

"port" set to 3306

Print a single line using an f-string that says:
"Container db-mysql is running image mysql:8.0 on port 3306."
"""
container = {
    "name" : "db-mysql",
    "image" : "mysql",
    "port" : 3306
}
print(f"Container {container["name"]} is running image {container['image']} on port {container['port']}.")