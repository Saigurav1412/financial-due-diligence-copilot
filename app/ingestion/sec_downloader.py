import os
import requests

from app.config import (
    FILINGS_DIR,
    SEC_SUBMISSIONS_URL,
    USER_AGENT,
    SEC_BASE_URL
)

from app.utils.logger import setup_logger


logger = setup_logger(__name__)


class SECDownloader:

    def __init__(self):

        self.headers = {
            "User-Agent": USER_AGENT
        }

    def get_company_filings(
        self,
        cik
    ):
        """
        Downloads the SEC submissions JSON
        for a company.
        """

        url = (
            f"{SEC_SUBMISSIONS_URL}/"
            f"CIK{cik}.json"
        )

        logger.info(
            f"Downloading SEC submission JSON for CIK {cik}"
        )

        response = requests.get(
            url,
            headers=self.headers,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    def get_latest_10k(
        self,
        cik
    ):

        data = self.get_company_filings(
            cik
        )

        recent = data["filings"]["recent"]

        forms = recent["form"]
        filing_dates = recent["filingDate"]
        accession_numbers = recent["accessionNumber"]
        primary_documents = recent["primaryDocument"]

        for i in range(len(forms)):

            if forms[i] == "10-K":

                logger.info(
                    f"Latest 10-K found ({filing_dates[i]})"
                )

                return {
                    "form": forms[i],
                    "filing_date": filing_dates[i],
                    "accession_number": accession_numbers[i],
                    "primary_document": primary_documents[i]
                }

        logger.warning(
            f"No 10-K found for CIK {cik}"
        )

        return None

    def build_filing_url(
        self,
        cik,
        accession_number,
        primary_document
    ):

        cik_no_zeros = str(int(cik))

        accession_clean = accession_number.replace(
            "-",
            ""
        )

        filing_url = (
            f"{SEC_BASE_URL}/Archives/edgar/data/"
            f"{cik_no_zeros}/"
            f"{accession_clean}/"
            f"{primary_document}"
        )

        logger.info(
            f"Constructed filing URL."
        )

        return filing_url

    def download_filing(
        self,
        filing_url,
        company_name
    ):

        logger.info(
            f"Downloading filing for {company_name}"
        )

        response = requests.get(
            filing_url,
            headers=self.headers,
            timeout=60
        )

        response.raise_for_status()

        company_folder = (
            f"{FILINGS_DIR}/{company_name.lower()}"
        )

        os.makedirs(
            company_folder,
            exist_ok=True
        )

        file_path = (
            f"{company_folder}/latest_10k.html"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(response.text)

        logger.info(
            f"Saved filing to {file_path}"
        )

        return file_path

    def download_latest_10k(
        self,
        company_name,
        cik
    ):

        filing = self.get_latest_10k(
            cik
        )

        if filing is None:

            raise ValueError(
                f"No 10-K filing found for {company_name}"
            )

        filing_url = self.build_filing_url(
            cik,
            filing["accession_number"],
            filing["primary_document"]
        )

        return self.download_filing(
            filing_url,
            company_name
        )


if __name__ == "__main__":

    company_name = input(
        "Company Name: "
    )

    cik = input(
        "CIK: "
    )

    downloader = SECDownloader()

    saved_file = downloader.download_latest_10k(
        company_name,
        cik
    )

    print("\nSaved To:")

    print(saved_file)