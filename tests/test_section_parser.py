from app.parsing.section_parser import SectionParser

BODY = "Text about the business. " * 60


def names(text):
    return [s["section"] for s in SectionParser().parse_sections(text)]


def test_references_do_not_start_a_section():
    text = (
        f"Item 1A. Risk Factors\n{BODY}\n"
        "See Part II, Item 8 of this Form 10-K.\n"
        "Item 8 of this Form 10-K has details.\n"
        "Item 7, “Management’s Discussion” explains this.\n"
        "Item 601 of Regulation S-K\n"
        f"{BODY}\nItem 8. Financial Statements\n{BODY}"
    )

    assert names(text) == [
        "Item 1A - Risk Factors",
        "Item 8 - Financial Statements",
    ]


def test_contents_page_is_kept_apart():
    text = (
        "Annual report\nItem 1. | Business | 1\n"
        f"Item 16. | Summary | 90\nForward-looking statements {BODY}\n"
        f"Item 1. Business\n{BODY}"
    )

    assert names(text) == ["Cover Page and Contents", "Item 1 - Business"]


def test_repeated_page_headers_are_merged():
    text = f"PART I\nItem 1A\n{BODY}\nPART I\nItem 1A\n{BODY}"

    assert names(text)[-1] == "Item 1A - Risk Factors"
    assert names(text).count("Item 1A - Risk Factors") == 1


def test_no_text_is_lost():
    text = f"Cover\nItem 1. Business\n{BODY}\nItem 2. Properties\nOffices"
    joined = "".join(
        s["text"] for s in SectionParser().parse_sections(text)
    )

    assert "".join(joined.split()) == "".join(text.split())


def test_financial_pages_after_the_last_items():
    filler = "Some words about the year. " * 500
    text = (
        f"Item 1. Business\n{BODY}\n"
        "Item 14. Principal Accountant Fees\nSee the proxy statement.\n"
        f"Management’s Discussion and Analysis\n{filler}\n"
        "Report of Independent Registered Public Accounting Firm | 62\n"
        "Report of Independent Registered Public Accounting Firm\n"
        f"{filler}\nManagement’s Discussion and Analysis\n{filler}"
    )

    assert names(text) == [
        "Item 1 - Business",
        "Item 14 - Principal Accountant Fees",
        "Item 7 - Management Discussion and Analysis",
        "Item 8 - Financial Statements",
    ]
