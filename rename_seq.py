import os

def rename_files_sequentially(folder="."):
    """
    Rename all files in the given folder sequentially.
    Example: 001.jpg, 002.png, 003.txt, ...
    """

    # list only files
    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    files.sort()  # sort alphabetically for consistent order

    n = 1
    for f in files:
        ext = os.path.splitext(f)[1]   # keep original extension (.jpg, .txt, etc.)
        new_name = f"{n:03d}{ext}"     # 001.jpg, 002.txt, ...
        old_path = os.path.join(folder, f)
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        print(f"Renamed: {f} -> {new_name}")
        n += 1

if __name__ == "__main__":
    rename_files_sequentially(".")  # "." means current folder
