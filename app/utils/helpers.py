import re


def normalize_company_name(company_name):

    company_name = company_name.lower()

    company_name = company_name.replace(".", "")

    company_name = company_name.replace(" ", "_")

    company_name = re.sub(
        r"[^a-z0-9_]",
        "",
        company_name
    )

    return company_name