import re

class TextCleaner:

    def clean(self, text):

        # Remove multiple newlines
        text = re.sub(r"\n{3,}", "\n\n", text)

        # Remove multiple spaces
        text = re.sub(r"[ \t]+", " ", text)

        # Remove empty lines
        lines = [
            line.strip()
            for line in text.split("\n")
            if line.strip()
        ]

        return "\n".join(lines)