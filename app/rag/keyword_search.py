import math
import re
from collections import Counter

# Words people use, and what filings call the same thing
FINANCE_TERMS = {
    "revenue": "total net sales revenues",
    "revenues": "net sales",
    "sales": "revenue",
    "sell": "net sales revenue",
    "sold": "net sales revenue",
    "profit": "net income",
    "profits": "net income",
    "profitable": "net income operating income",
    "earnings": "net income",
    "operating profit": "operating income",
    "eps": "diluted earnings per share",
    "cash flow": "net cash provided by operating activities",
    "cash from operations": "net cash provided by operating activities",
    "operations generate": "net cash provided by operating activities",
    "r&d": "research and development",
    "debt": "long-term debt",
    "borrowed": "long-term debt",
}

STOP_WORDS = set(
    "a an and are as at be by company did do does for from give has have "
    "how in is it its latest me much of on or that the there this to was "
    "were what which who with year".split()
)

# Standard BM25 settings
TERM_SATURATION = 1.2
LENGTH_WEIGHT = 0.75


def expand_query(query):
    """
    Adds the filing's own terms to a question, for example
    "diluted earnings per share" when it mentions "EPS".
    """

    text = query.lower()

    extra = [
        meaning
        for term, meaning in FINANCE_TERMS.items()
        if re.search(rf"\b{re.escape(term)}\b", text)
    ]

    return " ".join([query, *extra])


def words(text):

    text = text.lower().replace("r&d", "research and development")

    return [
        # "sales" and "sale" count as the same word
        word[:-1]
        if len(word) > 3 and word.endswith("s") and not word.endswith("ss")
        else word
        for word in re.findall(r"[a-z]+", text)
        if word not in STOP_WORDS
    ]


def keyword_scores(query, documents):
    """
    Scores each document by the words it shares with the
    query (BM25). Rare words count for more.
    """

    counts = [Counter(words(document)) for document in documents]
    lengths = [sum(count.values()) for count in counts]
    average = sum(lengths) / len(lengths) or 1

    scores = [0.0] * len(documents)

    for word in set(words(query)):

        found = sum(word in count for count in counts)

        if not found:
            continue

        rarity = math.log(
            1 + (len(documents) - found + 0.5) / (found + 0.5)
        )

        for i, count in enumerate(counts):

            penalty = TERM_SATURATION * (
                1 - LENGTH_WEIGHT
                + LENGTH_WEIGHT * lengths[i] / average
            )

            scores[i] += (
                rarity * count[word] * (TERM_SATURATION + 1)
                / (count[word] + penalty)
            )

    return scores
