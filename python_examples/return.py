# 1. Define the function with return
def format_endpoint(ip, port):
    #return f"http://{ip}:{port}"
    return "http://" + ip + ":" + str(port)

# 2. Call the function and catch the result in 'url'
url = format_endpoint("192.168.1.10", 8080)

# 3. Print the final result
print(url)
print(f"Sending health ping to: {url}")
print( {url})