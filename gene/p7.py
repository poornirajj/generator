import os

def scan_txt_files(directory, max_files):
    count = 0
    txt_files = (
        os.path.join(root, file)
        for root, _, files in os.walk(directory)
        for file in files if file.endswith('.txt')
    )

    for file_path in txt_files:
        if count >= max_files:
            break
        yield file_path
        count += 1

    return f"✅ Scanned {count} .txt files."
