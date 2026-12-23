from app.llm.gemini_client import GeminiClient
from app.services.pipeline import Pipeline

from app.utils.logger import setup_logger


logger = setup_logger(__name__)


class BackendService:
    """
    Acts as the bridge between the Streamlit UI
    and the backend services.
    """

    def __init__(self):

        logger.info(
            "Initializing Backend Service."
        )

        self.pipeline = Pipeline()

        self.client = GeminiClient()

    def search_companies(
        self,
        company_name
    ):
        """
        Returns every company matching the name.
        """

        return self.pipeline.search_companies(
            company_name
        )

    def load_company(
        self,
        company
    ):
        """
        Downloads, parses and indexes
        a company's SEC filing if needed.
        """

        logger.info(
            f"Loading company: {company['company']}"
        )

        company = self.pipeline.index_company(
            company
        )

        logger.info(
            f"Company loaded: {company['company']}"
        )

        return company

    def ask_question(
        self,
        company_name,
        question
    ):
        """
        Answers a financial question
        using Retrieval-Augmented Generation.
        """

        logger.info(
            f"Question for {company_name}: {question}"
        )

        result = self.client.ask(
            company_name=company_name,
            question=question
        )

        logger.info(
            "Question answered successfully."
        )

        return result

    def generate_report(
        self,
        company_name
    ):
        """
        Generates a Financial Due Diligence Report.
        """

        logger.info(
            f"Generating report for {company_name}"
        )

        report = (
            self.client.generate_due_diligence_report(
                company_name=company_name
            )
        )

        logger.info(
            "Report generated successfully."
        )

        return report

    def clear_company(self):
        """
        Reserved for future use.

        This can later clear cached company data,
        embeddings or temporary files.
        """

        logger.info(
            "Company session cleared."
        )

        return True