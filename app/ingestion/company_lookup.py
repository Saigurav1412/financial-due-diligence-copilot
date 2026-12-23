import requests

from app.config import (
    SEC_COMPANY_TICKERS_URL,
    USER_AGENT
)


class CompanyLookup:

    def __init__(self):

        self.headers = {
            "User-Agent": USER_AGENT,
            "Accept-Encoding": "gzip, deflate",
            "Host": "www.sec.gov"
        }

    def search(self, company_name: str):

        response = requests.get(
            SEC_COMPANY_TICKERS_URL,
            headers=self.headers,
            timeout=30
        )

        response.raise_for_status()

        companies = response.json()

        search_name = company_name.lower()

        exact_matches = []
        partial_matches = []

        for company in companies.values():

            title = company["title"]

            company_data = {
                "company": title,
                "ticker": company["ticker"],
                "cik": str(company["cik_str"]).zfill(10)
            }

            if title.lower() == search_name:
                exact_matches.append(company_data)

            elif search_name in title.lower():
                partial_matches.append(company_data)

        return exact_matches + partial_matches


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