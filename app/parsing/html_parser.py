from bs4 import BeautifulSoup
import os
import re


class HTMLParser:

    BLOCK_TAGS = [
        "p",
        "div",
        "table",
        "li",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6"
    ]

    def load_html(
        self,
        file_path
    ):

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    def extract_text(
        self,
        html_content
    ):

        soup = BeautifulSoup(
            html_content,
            "html.parser"
        )

        # Remove unnecessary tags
        for tag in soup(
            [
                "script",
                "style",
                "header",
                "footer"
            ]
        ):
            tag.decompose()

        # Remove the hidden XBRL metadata block. Every other
        # inline XBRL tag wraps text the reader can see
        # (figures, notes), so its contents must be kept.
        for tag in soup.find_all(["ix:header", "ix:hidden"]):
            tag.decompose()

        for tag in soup.find_all("br"):
            tag.replace_with("\n")

        # Put each table row on one line, so that figures
        # stay next to their labels.
        for row in soup.find_all("tr"):

            if row.find("tr"):
                continue

            row.replace_with(
                self.format_row(row) + "\n"
            )

        for tag in soup.find_all(self.BLOCK_TAGS):
            tag.insert_before("\n\n")
            tag.insert_after("\n\n")

        lines = [
            " ".join(line.split())
            for line in soup.get_text().split("\n")
        ]

        text = re.sub(
            r"\n{3,}",
            "\n\n",
            "\n".join(lines)
        )

        return text.strip()

    def format_row(
        self,
        row
    ):
        """
        Joins the cells of a table row,
        e.g. "Total net sales | $416,161 | 6%".
        """

        cells = [
            " ".join(cell.get_text(" ").split())
            for cell in row.find_all(["td", "th"])
        ]

        text = " | ".join(
            cell for cell in cells if cell
        )

        # Filings put currency signs, percent signs and
        # brackets in separate cells from the number.
        text = re.sub(r"([$€£(]) \| (?=[\d(.—–-])", r"\1", text)
        text = re.sub(r"(?<=[\d—–-]) \| ([%)])", r"\1", text)
        text = re.sub(r"\) \| %", ")%", text)
        text = re.sub(r"\( (?=[$€£\d.])", "(", text)
        text = re.sub(r"(?<=\d) \)", ")", text)

        return text

    def save_text(
        self,
        text,
        output_path
    ):

        os.makedirs(
            os.path.dirname(output_path),
            exist_ok=True
        )

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(text)

        return output_path

    def parse_file(
        self,
        html_path,
        output_path
    ):
        """
        Parses an SEC HTML filing
        and saves the cleaned text.
        """

        html = self.load_html(
            html_path
        )

        text = self.extract_text(
            html
        )

        return self.save_text(
            text,
            output_path
        )


if __name__ == "__main__":

    company_name = input("Company Name: ").lower()

    parser = HTMLParser()

    html_path = (
        f"data/filings/{company_name}/latest_10k.html"
    )

    output_path = (
        f"data/processed/{company_name}/latest_10k.txt"
    )

    saved_path = parser.parse_file(
        html_path,
        output_path
    )

    print("\nSaved:")
    print(saved_path)