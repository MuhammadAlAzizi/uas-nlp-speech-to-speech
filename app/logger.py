import os
from datetime import datetime

LOG_DIR = "logs"

os.makedirs(LOG_DIR, exist_ok=True)

def save_log(transcript, normalized, tagged, response):

    filename = datetime.now().strftime("%Y%m%d_%H%M%S.txt")

    path = os.path.join(LOG_DIR, filename)

    with open(path, "w", encoding="utf-8") as f:

        f.write("=== TRANSCRIPT ===\n")
        f.write(transcript + "\n\n")

        f.write("=== NORMALIZED ===\n")
        f.write(normalized + "\n\n")

        f.write("=== TAGGED ===\n")
        f.write(tagged + "\n\n")

        f.write("=== RESPONSE ===\n")
        f.write(response + "\n")