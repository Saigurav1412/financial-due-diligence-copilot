import re


class SectionParser:
    """
    Splits an SEC filing into its major sections.
    """

    SECTION_PATTERNS = [
        ("Item 1", "Business"),
        ("Item 1A", "Risk Factors"),
        ("Item 1B", "Unresolved Staff Comments"),
        ("Item 2", "Properties"),
        ("Item 3", "Legal Proceedings"),
        ("Item 4", "Mine Safety Disclosures"),
        ("Item 5", "Market Information"),
        ("Item 6", "Reserved"),
        ("Item 7", "Management Discussion and Analysis"),
        ("Item 7A", "Market Risk"),
        ("Item 8", "Financial Statements"),
        ("Item 9", "Changes and Disagreements"),
        ("Item 9A", "Controls and Procedures"),
        ("Item 9B", "Other Information"),
        ("Item 10", "Directors and Executive Officers"),
        ("Item 11", "Executive Compensation"),
        ("Item 12", "Security Ownership"),
        ("Item 13", "Related Party Transactions"),
        ("Item 14", "Principal Accountant Fees"),
        ("Item 15", "Exhibits and Financial Statement Schedules"),
        ("Item 16", "Form 10-K Summary")
    ]

    def parse_sections(
        self,
        text
    ):
        """
        Splits the filing into major SEC sections.

        Returns:
            [
                {
                    "section": "...",
                    "text": "..."
                }
            ]
        """

        sections = []

        pattern = re.compile(
            r"(Item\s+\d+[A-Z]?)",
            re.IGNORECASE
        )

        matches = list(
            pattern.finditer(text)
        )

        if not matches:

            return [
                {
                    "section": "Full Document",
                    "text": text
                }
            ]

        for i, match in enumerate(matches):

            start = match.start()

            if i == len(matches) - 1:

                end = len(text)

            else:

                end = matches[i + 1].start()

            section_text = text[start:end].strip()

            section_name = match.group()

            for item, title in self.SECTION_PATTERNS:

                if section_name.lower() == item.lower():

                    section_name = f"{item} - {title}"

                    break

            sections.append(
                {
                    "section": section_name,
                    "text": section_text
                }
            )

        return sections


if __name__ == "__main__":

    company_name = input(
        "Company Name: "
    ).strip().lower()

    file_path = (
        f"data/processed/{company_name}/latest_10k.txt"
    )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        text = file.read()

    parser = SectionParser()

    sections = parser.parse_sections(
        text
    )

    print(
        f"\nFound {len(sections)} sections\n"
    )

    for section in sections:

        print("=" * 80)
        print(section["section"])
        print("=" * 80)

        print(section["text"][:400])

        print("\n")