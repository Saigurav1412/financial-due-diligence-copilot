import streamlit as st


def company_card(company: dict):

    if not company:
        st.info("No company selected.")
        return

    st.markdown(
        f"""
        <div style="
            background:white;
            border-radius:16px;
            border:1px solid #E5E7EB;
            padding:24px;
            margin-bottom:20px;
            box-shadow:0 3px 10px rgba(0,0,0,0.06);
        ">

        <h2 style="
            margin:0;
            color:#111827;
        ">
            🏢 {company['company']}
        </h2>

        <hr style="margin:18px 0;">

        <table style="width:100%;">

        <tr>
            <td style="padding:8px;"><b>Ticker</b></td>
            <td>{company['ticker']}</td>
        </tr>

        <tr>
            <td style="padding:8px;"><b>CIK</b></td>
            <td>{company['cik']}</td>
        </tr>

        <tr>
            <td style="padding:8px;"><b>Status</b></td>
            <td style="color:#16a34a;font-weight:600;">
                ● Ready
            </td>
        </tr>

        </table>

        </div>
        """,
        unsafe_allow_html=True,
    )