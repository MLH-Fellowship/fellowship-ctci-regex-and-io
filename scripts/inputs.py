import os
import re

def task4():
    src_dir = "../inputs/split"
    dist_dir = "../dist"
    os.makedirs(dist_dir, exist_ok=True)

    for filename in os.listdir(src_dir):
        path = os.path.join(src_dir, filename)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()

        if len(text) <= 500:
            continue

        name, ext = os.path.splitext(filename)
        tokens = re.findall(r"\s*\S+\s*", text)
        chunks = []
        current = ""

        for token in tokens:
            if current and len(current + token) > 500:
                chunks.append(current)
                current = token
            else:
                current += token

        if current:
            chunks.append(current)

        for i, chunk in enumerate(chunks, start=1):
            out_path = os.path.join(dist_dir, f"{name}-{i}{ext}")
            with open(out_path, "w", encoding="utf-8") as out:
                out.write(chunk)

if __name__ == "__main__":
    task4()