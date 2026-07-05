# Enterprise Ticket Health Analyzer

## Project Overview

The Enterprise Ticket Health Analyzer is a Python-based application that simulates an enterprise support workflow by processing support tickets stored in JSON format. The application analyzes ticket health, identifies urgent incidents, generates customer updates, and produces structured management reports.

This project was built using a clean, modular architecture to demonstrate software engineering fundamentals that are essential for building future AI-powered enterprise applications.

---

## Features

* Reads ticket information from JSON files
* Converts ticket data into Python objects using Object-Oriented Programming (OOP)
* Identifies urgent support tickets based on severity
* Generates customer-friendly update messages
* Creates structured JSON reports
* Uses a clean multi-file project architecture
* Implements file handling and JSON error handling
* Uses Git for version control and GitHub for source code management

---

## Tech Stack

* Python
* Object-Oriented Programming (OOP)
* JSON
* Git
* GitHub

---

## Project Structure

```text
Enterprise_Ticket_Health_Analyser/
│
├── data/
│   └── tickets.json
│
├── outputs/
│   ├── customer_updates.json
│   ├── ticket_health_report.json
│   └── urgent_tickets.json
│
├── models.py
├── managers.py
├── file_handler.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How to Run

### Clone the repository

```bash
git clone https://github.com/banesi/enterprise-ticket-health-analyzer.git
```

### Move into the project

```bash
cd enterprise-ticket-health-analyzer
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the virtual environment

macOS / Linux

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python main.py
```

---

## Sample Output

The application generates structured reports inside the `outputs/` folder, including:

* `ticket_health_report.json`
* `urgent_tickets.json`
* `customer_updates.json`

---

## Skills Demonstrated

* Python Programming
* Object-Oriented Programming
* Modular Project Structure
* JSON Processing
* File Handling
* Error Handling
* Git Version Control
* GitHub Workflow

---

## Future Enhancements

This project serves as the foundation for a future AI-powered Enterprise Support Copilot.

Planned enhancements include:

* OpenAI API integration for AI-generated ticket summaries
* Retrieval-Augmented Generation (RAG) for enterprise knowledge base search
* FastAPI backend for API access
* AI-powered ticket classification and prioritization
* Automated customer response generation
* Agentic workflow for enterprise ticket triage
