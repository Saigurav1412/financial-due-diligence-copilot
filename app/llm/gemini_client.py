import os

from dotenv import load_dotenv
from google import genai

from app.config import (
    GEMINI_MODEL,
    TOP_K,
    REPORT_TOP_K
)
from app.rag.retriever import Retriever
from app.utils.logger import setup_logger


logger = setup_logger(__name__)


class GeminiClient:

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found in .env"
            )

        self.client = genai.Client(
            api_key=api_key
        )

        self.retriever = Retriever()

        logger.info("Gemini Client Initialized.")

    def build_prompt(
        self,
        company_name,
        question,
        retrieved_chunks
    ):
        """
        Creates the prompt sent to Gemini.
        """

        context = "\n\n".join(retrieved_chunks)

        return f"""
You are a Senior Financial Due Diligence Analyst.

You are analyzing the latest SEC filing of:

Company:
{company_name}

Use ONLY the SEC filing context below.

If the answer cannot be found, reply:

"The requested information is not available in the provided SEC filing."

====================================================

SEC Filing Context

====================================================

{context}

====================================================

Question

====================================================

{question}

====================================================

Instructions

====================================================

Return your answer using the following format.

Executive Summary

Key Findings

Business Impact

Potential Risks

Conclusion

Only use the SEC filing.

Do not hallucinate.

Do not use outside knowledge.
"""

    def ask(
        self,
        company_name,
        question
    ):
        """
        Answers a user's question using RAG.
        """

        logger.info(
            f"Generating answer for '{company_name}'"
        )

        results = self.retriever.retrieve(
            query=question,
            company_name=company_name,
            top_k=TOP_K
        )

        if not results["documents"]:

            logger.warning(
                f"No documents retrieved for {company_name}"
            )

            return {
                "answer": (
                    "No relevant information was found "
                    "for this company."
                ),
                "sources": []
            }

        chunks = results["documents"]

        prompt = self.build_prompt(
            company_name,
            question,
            chunks
        )

        try:

            logger.info(
                "Sending prompt to Gemini."
            )

            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt
            )

            logger.info(
                "Gemini response received."
            )

        except Exception:

            logger.exception(
                "Gemini API call failed."
            )

            raise

        return {
            "answer": response.text,
            "sources": results["metadatas"]
        }

    def generate_due_diligence_report(
        self,
        company_name
    ):
        """
        Generates a comprehensive Due Diligence Report.
        """

        logger.info(
            f"Generating Due Diligence Report for '{company_name}'"
        )

        report_query = """
Generate a comprehensive overview of the company including:

- Business Overview
- Products and Services
- Revenue Model
- Competitive Position
- Risk Factors
- Legal Proceedings
- Financial Highlights
- Management Discussion
"""

        results = self.retriever.retrieve(
            query=report_query,
            company_name=company_name,
            top_k=REPORT_TOP_K
        )

        if not results["documents"]:

            logger.warning(
                f"No filing information found for {company_name}"
            )

            return {
                "answer": (
                    "No filing information was found "
                    "for this company."
                ),
                "sources": []
            }

        context = "\n\n".join(
            results["documents"]
        )

        prompt = f"""
You are a Senior Financial Due Diligence Analyst.

Using ONLY the SEC filing context below,
prepare a professional Financial Due Diligence Report.

====================================================

SEC Filing Context

====================================================

{context}

====================================================

Instructions

====================================================

Generate the report using the following sections.

1. Executive Summary

2. Business Overview

3. Products and Services

4. Revenue Model

5. Competitive Position

6. Risk Factors

7. Legal Proceedings

8. Financial Highlights

9. Management Discussion

10. Overall Assessment

Use proper headings.

Use concise bullet points where appropriate.

Do not hallucinate.

Only use the SEC filing.
"""

        try:

            logger.info(
                "Sending Due Diligence Report prompt to Gemini."
            )

            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt
            )

            logger.info(
                "Due Diligence Report generated successfully."
            )

        except Exception:

            logger.exception(
                "Failed to generate Due Diligence Report."
            )

            raise

        return {
            "answer": response.text,
            "sources": results["metadatas"]
        }


if __name__ == "__main__":

    company_name = input(
        "Company Name: "
    ).strip()

    client = GeminiClient()

    print("\nChoose an option")
    print("1. Ask a Question")
    print("2. Generate Due Diligence Report")

    choice = input("\nChoice: ").strip()

    if choice == "1":

        question = input(
            "\nAsk a question: "
        ).strip()

        result = client.ask(
            company_name=company_name,
            question=question
        )

    elif choice == "2":

        result = client.generate_due_diligence_report(
            company_name=company_name
        )

    else:

        print("Invalid choice.")
        exit()

    print("\n")
    print("=" * 80)
    print("FINANCIAL DUE DILIGENCE REPORT")
    print("=" * 80)
    print()

    print(result["answer"])

    if result["sources"]:

        print("\n")
        print("=" * 80)
        print("SOURCES")
        print("=" * 80)

        for source in result["sources"]:

            if "section" in source:

                print(
                    f"• {source['section']}"
                )

            else:

                print(
                    f"• Chunk {source['chunk_number']}"
                )