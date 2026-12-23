from app.ingestion.company_lookup import CompanyLookup
from app.ingestion.sec_downloader import SECDownloader
from app.parsing.html_parser import HTMLParser
from app.rag.ingest_chunks import ingest_chunks
from app.rag.vector_store import VectorStore
from app.utils.helpers import normalize_company_name
from app.utils.logger import setup_logger


logger = setup_logger(__name__)


class Pipeline:

    def __init__(self):

        self.lookup = CompanyLookup()
        self.downloader = SECDownloader()
        self.parser = HTMLParser()
        self.vector_store = VectorStore()

    def search_companies(
        self,
        company_name
    ):
        """
        Returns every company matching the name.
        Raises ValueError if there are none.
        """

        logger.info(
            f"Searching SEC database for '{company_name}'"
        )

        results = self.lookup.search(company_name)

        if not results:

            logger.warning(
                f"No company found matching '{company_name}'"
            )

            raise ValueError(
                f"No company found matching '{company_name}'."
            )

        return results

    def prepare_company(
        self,
        company_name
    ):
        """
        Finds a company by name, asking in the terminal
        if several match, then prepares its latest 10-K.
        """

        print("\nSearching SEC database...")

        results = self.search_companies(company_name)

        if len(results) == 1:

            company = results[0]

        else:

            logger.info(
                f"Multiple companies found for '{company_name}'"
            )

            print("\nMultiple companies found:\n")

            for i, result in enumerate(results, start=1):

                print(
                    f"{i}. "
                    f"{result['company']} "
                    f"({result['ticker']})"
                )

            while True:

                try:

                    choice = int(
                        input("\nSelect Company: ")
                    )

                    if 1 <= choice <= len(results):
                        break

                    print("Invalid selection.")

                except ValueError:

                    print("Please enter a number.")

            company = results[choice - 1]

        return self.index_company(company)

    def index_company(
        self,
        company
    ):
        """
        Downloads, parses and indexes a company's
        latest 10-K filing if it is not already indexed.
        """

        company_folder = normalize_company_name(
            company["company"]
        )

        logger.info(
            f"Selected company: {company['company']} "
            f"({company['ticker']})"
        )

        print(f"\nSelected Company : {company['company']}")
        print(f"Ticker           : {company['ticker']}")
        print(f"CIK              : {company['cik']}")

        # Check if already indexed

        if self.vector_store.company_exists(company_folder):

            logger.info(
                f"{company['company']} already indexed."
            )

            print("\n✓ Company already indexed.")
            print("✓ Skipping download and ingestion.")

            return company

        try:

            logger.info(
                f"Downloading latest 10-K for {company['company']}"
            )

            print("\nDownloading latest 10-K...")

            html_path = self.downloader.download_latest_10k(
                company_name=company_folder,
                cik=company["cik"]
            )

            logger.info(
                f"Downloaded filing to {html_path}"
            )

            print("✓ Download Complete")

            processed_file = (
                f"data/processed/{company_folder}/latest_10k.txt"
            )

            logger.info("Parsing SEC filing")

            print("\nParsing filing...")

            self.parser.parse_file(
                html_path=html_path,
                output_path=processed_file
            )

            logger.info(
                f"Saved parsed filing to {processed_file}"
            )

            print("✓ Parsing Complete")

            logger.info(
                "Generating embeddings and indexing..."
            )

            print("\nGenerating embeddings...")

            ingest_chunks(
                company_name=company_folder,
                file_path=processed_file
            )

            logger.info(
                f"{company['company']} indexed successfully."
            )

            print("✓ Vector Store Updated")

            return company

        except Exception:

            logger.exception(
                f"Pipeline failed for {company['company']}"
            )

            raise