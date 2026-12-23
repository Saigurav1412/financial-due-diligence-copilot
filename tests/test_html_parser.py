from app.parsing.html_parser import HTMLParser


def extract(html):
    return HTMLParser().extract_text(html)


def test_keeps_tagged_figures_next_to_their_label():
    text = extract(
        "<table><tr><td>Total revenue</td><td>$</td>"
        "<td><ix:nonFraction name='us-gaap:Revenues'>281,724"
        "</ix:nonFraction></td><td></td><td>15</td><td>%</td></tr>"
        "<tr><td>Other expense</td><td>(</td>"
        "<td><ix:nonFraction sign='-'>321</ix:nonFraction></td>"
        "<td>)</td></tr>"
        "<tr><td>Tax</td><td><span>(</span><span>267</span>"
        "<span>)</span></td></tr></table>"
    )

    assert text == (
        "Total revenue | $281,724 | 15%\n"
        "Other expense | (321)\n"
        "Tax | (267)"
    )


def test_keeps_tagged_text_and_nested_figures():
    text = extract(
        "<ix:nonNumeric name='us-gaap:DebtTextBlock'><div>Debt was $"
        "<ix:nonFraction>91.3</ix:nonFraction> billion.</div>"
        "</ix:nonNumeric>"
    )

    assert text == "Debt was $91.3 billion."


def test_removes_hidden_xbrl_metadata():
    text = extract(
        "<div style='display:none'><ix:header><ix:hidden>"
        "<ix:nonNumeric>0000320193</ix:nonNumeric></ix:hidden>"
        "<ix:resources><xbrli:context>c-1</xbrli:context>"
        "</ix:resources></ix:header></div><p>Visible</p>"
    )

    assert text == "Visible"


def test_separates_blocks_but_not_inline_text():
    text = extract(
        "<div><span>Item 1A.</span><span> Risk</span></div><p>Next</p>"
    )

    assert text == "Item 1A. Risk\n\nNext"
