from datetime import datetime

from config import LOG_FILE


class Logger:

    def log(self, speaker, message):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(LOG_FILE, "a", encoding="utf-8") as file:

            file.write(
                f"[{timestamp}] {speaker}: {message}\n"
            )