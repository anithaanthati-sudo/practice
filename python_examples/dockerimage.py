

def build_image_tag(app_name,version):
    return f"{app_name}:{version}"


full_tag = build_image_tag("nginx","1.25")
print(f"Pulling image: {full_tag}")