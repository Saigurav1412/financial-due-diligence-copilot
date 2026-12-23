# ============================================
# Project Configuration
# ============================================

# Embedding Model

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Gemini

GEMINI_MODEL = "gemini-2.5-flash"

# Chunking (in tokens)
# The embedding model ignores text beyond 256 tokens,
# two of which it adds itself.

CHUNK_SIZE = 250
CHUNK_OVERLAP = 40

# Retrieval

TOP_K = 8
REPORT_TOP_K = 4  # per report topic

# ChromaDB

VECTOR_DB_PATH = "data/vectors"
COLLECTION_NAME = "sec_filings"
INDEX_STATUS_COLLECTION = "sec_filings_status"

# Increase this when parsing or chunking code changes,
# so that companies are indexed again.
INDEX_VERSION = 3

# Data Paths

FILINGS_DIR = "data/filings"
PROCESSED_DIR = "data/processed"

# SEC

SEC_BASE_URL = "https://www.sec.gov"
SEC_SUBMISSIONS_URL = "https://data.sec.gov/submissions"
SEC_COMPANY_TICKERS_URL = (
    "https://www.sec.gov/files/company_tickers.json"
)

USER_AGENT = (
    "FinancialDueDiligenceCopilot your-email@example.com"
)