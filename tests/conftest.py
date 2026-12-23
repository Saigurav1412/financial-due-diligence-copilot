import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# The web pages import "components", "services" and "utils"
# from the streamlit folder, as they do when the app runs
for folder in (ROOT, ROOT / "streamlit"):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))
