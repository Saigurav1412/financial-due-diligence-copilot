from bs4 import BeautifulSoup
import os
import re


class HTMLParser:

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

        # Remove XBRL tags
        for tag in soup.find_all():

            if tag.name:

                tag_name = tag.name.lower()

                if (
                    tag_name.startswith("ix:")
                    or tag_name.startswith("xbrli:")
                    or tag_name.startswith("link:")
                    or tag_name.startswith("dei:")
                    or tag_name.startswith("us-gaap:")
                ):
                    tag.decompose()

        text = soup.get_text(separator="\n")

        text = re.sub(
            r"\n{3,}",
            "\n\n",
            text
        )

        text = text.strip()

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