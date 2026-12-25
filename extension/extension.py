def main():
    name = input("File name: ")
    if name.endswith(".gif"):
        print(f"image/gif")
    elif name.endswith(".jpg") or name.endswith(".jpeg"):
        -print(f"image/jpeg")
    elif name.endswith(".png"):
        print(f"image/png")
    elif name.endswith(".txt"):
        print(f"image/txt")
    elif name.endswith(".zip"):
        print(f"image/zip")
    elif name.endswith(".pdf"):
        print(f"image/pdf")
    else:
        print(f"Not valid")

main()