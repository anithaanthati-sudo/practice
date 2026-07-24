

def check_port(port):
    if port == 80 or port == 443:
        print(f"Port {port} is standard web traffic")
    else:
        print(f"Port {port} is a custom/internal port.")

#calling fun
check_port(443)
check_port(8080)
