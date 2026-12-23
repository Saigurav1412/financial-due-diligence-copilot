from functools import partial

from app.llm.gemini_client import GeminiClient
from app.services.pipeline import Pipeline
from app.utils.helpers import normalize_company_name
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


def main():

    logger.info("Financial Due Diligence Copilot Started")

    print("=" * 60)
    print("Financial Due Diligence Copilot")
    print("=" * 60)

    pipeline = Pipeline()

    client = GeminiClient()

    while True:

        company_name = input(
            "\nEnter Company Name ('exit' to quit): "
        ).strip()

        if company_name.lower() == "exit":

            logger.info("Application Closed")

            print("\nGoodbye!")

            break

        if not company_name:

            print("\nPlease enter a company name.")

            continue

        try:

            logger.info(
                f"Preparing pipeline for company: {company_name}"
            )

            company = pipeline.prepare_company(
                company_name
            )

            logger.info(
                f"Company ready: {company['company']}"
            )

        except Exception as e:

            logger.exception(
                f"Failed to prepare pipeline for {company_name}"
            )

            print(f"\nError: {e}")

            continue

        company_folder = normalize_company_name(
            company["company"]
        )

        print("\n")
        print("=" * 60)
        print(f"Ready to Analyze: {company['company']}")
        print("=" * 60)

        while True:

            print("\nChoose an option\n")

            print("1. Ask a Question")
            print("2. Generate Due Diligence Report")
            print("3. Change Company")
            print("4. Exit")

            choice = input("\nChoice: ").strip()

            if choice == "1":

                question = input(
                    "\nAsk a question: "
                ).strip()

                if not question:

                    print("\nPlease enter a question.")

                    continue

                title = "ANSWER"

                logger.info(
                    f"Question asked for {company['company']}: {question}"
                )

                generate = partial(
                    client.ask,
                    company_name=company_folder,
                    question=question
                )

            elif choice == "2":

                logger.info(
                    f"Generating Due Diligence Report for {company['company']}"
                )

                print("\nGenerating report...\n")

                title = "FINANCIAL DUE DILIGENCE REPORT"

                generate = partial(
                    client.generate_due_diligence_report,
                    company_name=company_folder
                )

            elif choice == "3":

                logger.info(
                    f"Changing company from {company['company']}"
                )

                break

            elif choice == "4":

                logger.info("Application Closed")

                print(
                    "\nThank you for using the Financial Due Diligence Copilot!"
                )

                return

            else:

                logger.warning(
                    f"Invalid menu choice: {choice}"
                )

                print("\nInvalid option.")

                continue

            try:

                result = generate()

            except Exception as e:

                logger.exception("Request failed.")

                print(f"\nError: {e}")

                continue

            print("\n")
            print("=" * 80)
            print(title)
            print("=" * 80)
            print()

            print(result["answer"])

            if result["sources"]:

                print("\n")
                print("-" * 80)
                print("Sources")
                print("-" * 80)

                for source in result["sources"]:

                    if "section" in source:

                        print(
                            f"• {source['section']}"
                        )

                    else:

                        print(
                            f"• Chunk {source['chunk_number']}"
                        )


if __name__ == "__main__":

    main()