# AI Data Analyst Copilot

An AI-powered data analytics application built using **Python, Streamlit, Gemini API, SQL, and Plotly**. It helps users explore datasets, perform analysis, generate visualizations, extract business insights, and create reports through an interactive interface.

## Project Overview

AI Data Analyst Copilot is designed to simplify the data analysis workflow. Users can upload CSV or Excel datasets and interact with their data using analytical tools and an AI-powered assistant.

## Key Features

## Application Screenshots

### 1. Complete Application Overview
![Application Overview](screenshots/app_dashboard.png)

### 2. Home Dashboard
![Home Dashboard](screenshots/home_dashboard.png)

### 3. Interactive Dashboard
![Interactive Dashboard](screenshots/interactive_dashboard.png)

### 4. AI Agent
![AI Agent](screenshots/ai_agent.png)

### 5. Business Insights
![Business Insights](screenshots/business_insights.png)

- **Dataset Upload:** Upload CSV and Excel files.
- **Data Profiling:** Automatic dataset overview, statistics, and data quality checks.
- **Data Cleaning:** Handle missing values and duplicate records.
- **Interactive Dashboard:** Explore data using filters, KPIs, and interactive charts.
- **Chart Builder:** Generate Bar, Line, Pie, Scatter, and Histogram charts.
- **AI Business Insights:** Generate summaries, findings, and recommendations.
- **AI Data Analyst:** Ask questions about datasets using natural language.
- **SQL Assistant:** Generate and execute SQL queries using natural language.
- **AI Agent:** Execute multi-step analytical tasks using different tools.
- **Report Generation:** Generate downloadable analytical reports in Markdown and PDF formats.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| AI Integration | Google Gemini API |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly |
| Database | SQLite |
| SQL | SQLAlchemy |
| PDF Reports | ReportLab |
| Environment Management | Python Virtual Environment |

## Project Structure

```text
AI-Data-Analyst-Copilot/
│
├── data/
│   └── sample_sales.csv
│
├── pages/
│   ├── 0_Home.py
│   ├── 2_Data_Cleaning.py
│   ├── 3_Chart_Builder.py
│   ├── 4_Business_Insights.py
│   ├── 5_SQL_Assistant.py
│   ├── 6_Report_Generator.py
│   ├── 7_Interactive_Dashboard.py
│   └── 8_AI_Agent.py
│
├── tools/
│   ├── agent_engine.py
│   ├── chart_tools.py
│   └── data_tools.py
│
├── utils/
│   ├── ai_analyst.py
│   ├── business_insights.py
│   ├── data_cleaner.py
│   ├── data_manager.py
│   ├── nl_sql.py
│   ├── report_generator.py
│   └── sql_engine.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nikhilkulabkar/AI-Data-Analyst-Copilot.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Data-Analyst-Copilot
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your `.env` file or API key to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Sample Dataset

A sample sales dataset is included in the `data/` folder to help users explore the application's features.

Users can also upload their own CSV or Excel datasets.

## Future Enhancements

- Advanced AI-powered data analysis.
- More intelligent agent workflows.
- Additional visualization options.
- Cloud deployment.
- Enhanced data validation and reporting.

## Author

**Nikhil Kulabkar**

B.Sc. Information Technology

- GitHub: https://github.com/nikhilkulabkar

---

If you find this project useful, consider giving it a star on GitHub!