import os
import re

GENERATED_FOLDER = "generated"

os.makedirs(GENERATED_FOLDER, exist_ok=True)

def extract_files(text):

    pattern = r"\[FILENAME:\s*(.*?)\]\n(.*?)(?=\[FILENAME:|$)"

    matches = re.findall(
        pattern,
        text,
        re.DOTALL
    )

    files = []

    for filename, content in matches:

        filename = filename.strip()

        path = os.path.join(
            GENERATED_FOLDER,
            filename
        )

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(content.strip())

        files.append(path)

    return files