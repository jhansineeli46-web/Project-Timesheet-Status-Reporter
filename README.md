# 📊 Project Timesheet Status Reporter

## 📌 Project Overview

The Project Timesheet Status Reporter is an application designed to analyze employee timesheets, monitor project effort, track budget utilization, and generate weekly project status reports.

It uses Python, Streamlit, Pandas, and Generative AI technologies to support project monitoring and reporting.

## 🎯 Objectives

- Analyze employee timesheet records.
- Monitor project-wise working hours.
- Track project budget utilization.
- Identify unusual daily working-hour entries.
- Generate meaningful project status reports.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Groq API
- Generative AI

## 📂 Project Structure

```text
Project-Timesheet-Status-Reporter/
│
├── data/
│   └── timesheets.csv
│
├── prompts/
│
├── app.py
├── generate.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate the dataset

```bash
python generate.py
```

### 4. Run the application

```bash
streamlit run app.py
```

## 📈 Application Features

- Interactive dashboard
- Project effort analysis
- Budget utilization monitoring
- Project health status indicators
- Timesheet record filtering
- CSV data export

## 🔐 API Configuration

Store your Groq API key securely using Streamlit secrets.

Never upload API keys, passwords, or private credentials to GitHub.

## 👨‍💻 Project Information

**Project:** Project Timesheet Status Reporter

**Category:** Artificial Intelligence / Generative AI

**Framework:** Streamlit

**Language:** Python

---

Developed as an AI-based mini project.
