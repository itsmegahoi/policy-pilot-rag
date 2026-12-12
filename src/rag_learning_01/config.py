import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
DOCS_DIR = ROOT / "data" / "docs"
CHROMA_DIR = str(ROOT / "chroma_db")
COLLECTION_NAME = "hr_policies"

EMBEDDING_MODEL = "text-embedding-3-small"
CHAT_MODEL = "gpt-4o-mini"
TOP_K = 5

DOC_TYPES = {
    "01_leave_policy.md": "policy",
    "02_work_from_home_policy.md": "policy",
    "03_expense_reimbursement_policy.md": "policy",
    "04_code_of_conduct.md": "policy",
    "05_maternity_paternity_policy.md": "policy",
    "06_policy_updates_2026.md": "circular",
}

HEADERS_TO_SPLIT_ON = [("#", "h1"), ("##", "h2"), ("###", "h3")]


def require_api_key() -> None:
    load_dotenv(ROOT / ".env")
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is missing. Add it to your .env file.")
