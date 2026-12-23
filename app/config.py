# ============================================
# Project Configuration
# ============================================

# Embedding Model

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Gemini

GEMINI_MODEL = "gemini-2.5-flash"

# Chunking

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retrieval

TOP_K = 5
REPORT_TOP_K = 20

# ChromaDB

VECTOR_DB_PATH = "data/vectors"
COLLECTION_NAME = "sec_filings"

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