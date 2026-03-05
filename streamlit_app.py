import streamlit as st
import asyncio
import os
import sqlite3
import pandas as pd
from agents.workflow_graph import build_graph

REPORT_DB = "report_history.db"


def init_db():
    conn = sqlite3.connect(REPORT_DB)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        pdf_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_report(question, pdf_path):
    conn = sqlite3.connect(REPORT_DB)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO reports (question, pdf_path) VALUES (?, ?)",
        (question, pdf_path)
    )

    conn.commit()
    conn.close()


def get_reports():
    conn = sqlite3.connect(REPORT_DB)
    df = pd.read_sql("SELECT * FROM reports ORDER BY created_at DESC", conn)
    conn.close()
    return df


async def run_agents(question):
    graph = build_graph()

    result = await graph.ainvoke({
        "question": question
    })

    return result


# ---------------- UI ---------------- #

st.set_page_config(page_title="Agentic AI Report Generator", layout="wide")

st.title("Agentic AI Analytics System")

init_db()

tab1, tab2 = st.tabs(["Ask Question", "Report History"])


# -------- TAB 1 -------- #

with tab1:

    question = st.text_input("Ask a database question")

    if st.button("Generate Report"):

        if question.strip() == "":
            st.warning("Please enter a question")
        else:

            with st.spinner("Agents are working..."):

                result = asyncio.run(run_agents(question))

                pdf_path = result.get("pdf_path")

                st.success("Report Generated")

                if "summary" in result:
                    st.subheader("Summary")
                    st.write(result["summary"])

                if pdf_path and os.path.exists(pdf_path):

                    save_report(question, pdf_path)

                    with open(pdf_path, "rb") as file:
                        st.download_button(
                            "Download PDF Report",
                            file,
                            file_name=os.path.basename(pdf_path)
                        )


# -------- TAB 2 -------- #

with tab2:

    st.subheader("Generated Reports")

    df = get_reports()

    if df.empty:
        st.info("No reports generated yet")

    else:
        for _, row in df.iterrows():

            col1, col2, col3 = st.columns([4, 2, 1])

            col1.write(row["question"])
            col2.write(row["created_at"])

            if os.path.exists(row["pdf_path"]):
                with open(row["pdf_path"], "rb") as file:
                    col3.download_button(
                        "Download",
                        file,
                        file_name=os.path.basename(row["pdf_path"]),
                        key=row["id"]
                    )