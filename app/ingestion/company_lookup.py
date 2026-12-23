import re

import requests

from app.config import (
    SEC_COMPANY_TICKERS_URL,
    USER_AGENT
)


class CompanyLookup:

    # Well-known names that differ from the SEC's
    ALIASES = {
        "google": "alphabet",
        "facebook": "meta platforms"
    }

    def __init__(self):

        self.headers = {
            "User-Agent": USER_AGENT,
            "Accept-Encoding": "gzip, deflate",
            "Host": "www.sec.gov"
        }

    @staticmethod
    def words(name):
        """
        "McDonald's Corp." -> ["mcdonalds", "corp"]
        """

        name = re.sub(r"['’.]", "", name.lower())

        return re.findall(r"[a-z0-9]+", name)

    def match_rank(self, search_words, company):
        """
        Returns how well a company matches (0 is best),
        or None if it does not match.
        """

        query = "".join(search_words)
        title_words = self.words(company["title"])

        if title_words == search_words:
            return 0

        if "".join(self.words(company["ticker"])) == query:
            return 1

        rank = None

        for start in range(len(title_words)):

            # Joining the words lets "JP Morgan" match
            # "JPMORGAN" and "Coca-Cola" match "COCA COLA"
            rest = "".join(title_words[start:])

            if not rest.startswith(query):
                continue

            length = 0
            whole_word = False

            for word in title_words[start:]:

                length += len(word)

                if length == len(query):
                    whole_word = True

            if whole_word:
                return 1 if start == 0 else 2

            rank = 3

        return rank

    def search(self, company_name: str):

        search_words = self.words(company_name)

        if not search_words:
            return []

        alias = self.ALIASES.get("".join(search_words))

        if alias:
            search_words = self.words(alias)

        response = requests.get(
            SEC_COMPANY_TICKERS_URL,
            headers=self.headers,
            timeout=30
        )

        response.raise_for_status()

        matches = {}

        for company in response.json().values():

            rank = self.match_rank(search_words, company)

            if rank is None:
                continue

            cik = str(company["cik_str"]).zfill(10)

            # A company has one entry per share class
            if cik in matches and matches[cik][0] <= rank:
                continue

            matches[cik] = (
                rank,
                {
                    "company": company["title"],
                    "ticker": company["ticker"],
                    "cik": cik
                }
            )

        if not matches:
            return []

        ranks = {rank for rank, _ in matches.values()}

        # An exact name wins outright. Partial words, such as
        # "metals" for "Meta", only count if nothing else fits.
        if 0 in ranks:
            allowed = {0}
        elif ranks & {1, 2}:
            allowed = {1, 2}
        else:
            allowed = {3}

        return [
            company
            for rank, company in sorted(
                matches.values(),
                key=lambda match: match[0]
            )
            if rank in allowed
        ]


if __name__ == "__main__":

    lookup = CompanyLookup()

    company_name = input("Enter company name: ")

    results = lookup.search(company_name)

    if not results:
        print("\nNo matching companies found.")

    else:
        print()

        for i, company in enumerate(results, start=1):

            print(
                f"{i}. "
                f"{company['company']} "
                f"({company['ticker']})"
            )