# Agentic-AI-

# Agentic AI Report Generation System

A **Multi-Agent AI system** that converts natural language questions into SQL queries, analyzes the results, generates charts, and produces **automated PDF reports**.

This project demonstrates how **Agentic AI workflows** can automate data analysis tasks using modern AI orchestration frameworks.

---

# Project Overview

This system allows a user to ask questions such as:

> "Show top 5 customers by account balance"

The AI system will automatically:

1. Generate a SQL query
2. Execute the query on the database
3. Analyze the results
4. Generate visual charts
5. Create a professional PDF report
6. Display everything inside a dashboard

---

# Architecture

The system uses multiple specialized AI agents coordinated by a workflow graph.

User Question
↓
Planner Agent
↓
Query Agent
↓
SQL Validator Agent
↓
Analysis Agent
↓
Chart Agent
↓
PDF Generation Agent

---

# Agents in the System

### Planner Agent

Determines the workflow steps required to answer the question.

### Query Agent

Converts natural language questions into SQL queries.

### SQL Validator Agent

Checks and corrects SQL queries before execution.

### Analysis Agent

Analyzes database results and generates business insights.

### Chart Agent

Creates visualizations from query results.

### PDF Agent

Generates a professional PDF report including:

* Question
* Analysis
* Charts
* Summary

---

# Technology Stack

* Python
* LangGraph
* Groq LLM API
* Streamlit
* SQLite
* Pandas
* Matplotlib
* ReportLab

---

# Project Structure

```
Report Generation Agent
│
├── agents
│   ├── base_agent.py
│   ├── planner_agent.py
│   ├── query_agent.py
│   ├── sql_validator_agent.py
│   ├── analysis_agent.py
│   ├── chart_agent.py
│   ├── pdf_agent.py
│   └── workflow_graph.py
│
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

