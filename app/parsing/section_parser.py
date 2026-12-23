import re


class SectionParser:
    """
    Splits an SEC filing into its major sections.
    """

    SECTION_PATTERNS = [
        ("Item 1", "Business"),
        ("Item 1A", "Risk Factors"),
        ("Item 1B", "Unresolved Staff Comments"),
        ("Item 1C", "Cybersecurity"),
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
        ("Item 9C", "Foreign Jurisdictions Disclosure"),
        ("Item 10", "Directors and Executive Officers"),
        ("Item 11", "Executive Compensation"),
        ("Item 12", "Security Ownership"),
        ("Item 13", "Related Party Transactions"),
        ("Item 14", "Principal Accountant Fees"),
        ("Item 15", "Exhibits and Financial Statement Schedules"),
        ("Item 16", "Form 10-K Summary")
    ]

    # A heading starts its own line: "Item 8. Financial
    # Statements", "Item 8 | Financial Statements" or just
    # "Item 8". References such as "Item 8 of this Form 10-K"
    # or 'Item 8, "Financial Statements"' are not headings.
    HEADING = re.compile(
        r"^[ \t]*(?:part\s+[ivx]+\W+)?"
        r"items?\s+(\d+[a-c]?)"
        r"(?:\s+(?:and|&)\s+\d+[a-c]?)?"
        r"(?=\s*(?:[.:|—–-]|$)|[ \t]+[A-Z\[(])",
        re.IGNORECASE | re.MULTILINE
    )

    # Contents page entries are shorter than this
    MIN_SECTION_LENGTH = 1000

    # Some companies print their financial pages after the
    # last items instead of under Items 7 and 8. These lines
    # show where each part begins.
    FINANCIAL_PAGES = re.compile(
        r"^(?:"
        r"(?P<discussion>management[’']s discussion and analysis"
        r"(?: of financial condition and results of operations)?"
        r"(?: \| financial table.*)?)"
        r"|(?P<statements>reports? of independent registered "
        r"public accounting firm(?: \(.*\))?)"
        r"|(?P<exhibits>(?:exhibit index|index to exhibits))"
        r")$",
        re.IGNORECASE | re.MULTILINE
    )

    # Items 10 to 16 are short unless they hold those pages
    MIN_FINANCIAL_PAGES_LENGTH = 20000

    FRONT_MATTER = "Cover Page and Contents"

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

        titles = {
            item.lower(): f"{item} - {title}"
            for item, title in self.SECTION_PATTERNS
        }

        headings = []

        for match in self.HEADING.finditer(text):

            name = titles.get(
                f"item {match.group(1).lower()}"
            )

            # Skips "Item 601 of Regulation S-K" and
            # sentences the pattern's IGNORECASE lets in
            following = text[match.end():].lstrip(" \t")[:1]

            if name and not following.islower():

                headings.append((match.start(), name))

        if not headings:

            return [
                {
                    "section": "Full Document",
                    "text": text
                }
            ]

        ends = [
            start for start, _ in headings[1:]
        ] + [len(text)]

        # The body begins at the first section with real
        # content. Everything before it is the cover page
        # and the table of contents. If the first item comes
        # up again later, this is still the contents page.
        names = [name for _, name in headings]

        body = next(
            (
                i
                for i, (start, name) in enumerate(headings)
                if ends[i] - start >= self.MIN_SECTION_LENGTH
                and (
                    name == names[0]
                    or names[0] not in names[i + 1:]
                )
            ),
            0
        )

        pieces = [
            (self.FRONT_MATTER, text[:headings[body][0]])
        ]

        pieces += [
            (name, text[start:end])
            for (start, name), end in zip(
                headings[body:],
                ends[body:]
            )
        ]

        sections = []

        for name, piece in pieces:

            piece = piece.strip()

            if not piece:
                continue

            # Filings that repeat "Item 1A" at the top of
            # each page produce the same section many times
            if sections and sections[-1]["section"] == name:

                sections[-1]["text"] += "\n\n" + piece

            else:

                sections.append(
                    {
                        "section": name,
                        "text": piece
                    }
                )

        return self.label_financial_pages(
            sections,
            titles
        )

    def label_financial_pages(
        self,
        sections,
        titles
    ):
        """
        Gives financial pages printed inside Items 10 to 16
        the names of the items they belong to.
        """

        result = []

        for section in sections:

            name = section["section"]
            text = section["text"]

            if (
                not re.match(r"Item 1[0-6] ", name)
                or len(text) < self.MIN_FINANCIAL_PAGES_LENGTH
            ):

                result.append(section)

                continue

            labels = {
                "discussion": titles["item 7"],
                "statements": titles["item 8"],
                "exhibits": name
            }

            starts = [(0, name)]

            for match in self.FINANCIAL_PAGES.finditer(text):

                label = labels[match.lastgroup]
                current = starts[-1][1]

                # The statements refer back to the discussion,
                # but never return to it
                if (
                    label == current
                    or match.lastgroup == "discussion"
                    and current == titles["item 8"]
                ):
                    continue

                starts.append((match.start(), label))

            ends = [
                start for start, _ in starts[1:]
            ] + [len(text)]

            result += [
                {
                    "section": label,
                    "text": text[start:end].strip()
                }
                for (start, label), end in zip(starts, ends)
                if text[start:end].strip()
            ]

        return result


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