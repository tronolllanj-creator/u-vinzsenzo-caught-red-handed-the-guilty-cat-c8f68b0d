import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cat_path = os.path.join(base_dir, "cat.jpg")
    
    with open(cat_path, "rb") as f:
        data = f.read()
        
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("Invalid JPEG magic bytes")
        
    if len(data) > 1048576:
        raise ValueError("File too large")
        
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
        
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.png", "wb") as f:
                f.write(data)
        except Exception:
            pass
            
    print(f"Guilty cat picture successfully written to {path}, size: {len(data)} bytes.")

if __name__ == "__main__":
    main()
