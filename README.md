<div align="center">

# ✈️ AeroLens

**Explore flight data. Discover meaningful insights.**

[![Launch AeroLens](https://img.shields.io/badge/Launch%20AeroLens-FF4B4B?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0IiBmaWxsPSJub25lIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCI%2BPHBhdGggZD0iTTEzIDVoNnY2TTE5IDVsLTkgOU0xOSAxM3Y2SDVWNWg2Ii8%2BPC9zdmc%2B)](https://aerolensbyumarsayyed.streamlit.app)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Neon](https://img.shields.io/badge/Neon-00875A?style=for-the-badge&logo=neon&logoColor=white)
![MIT License](https://img.shields.io/badge/MIT_License-EAB308?style=for-the-badge&logo=opensourceinitiative&logoColor=white)

</div>

## Overview

**AeroLens** is an interactive flight analytics dashboard built with Python, Streamlit and PostgreSQL. It makes flight data easier to explore by combining SQL queries, route-based filtering and interactive data visualizations in a single application.

The project demonstrates the integration of database management, data analysis and dashboard development using real-world flight data.

## Features

- **Flight search:** Explore available flights by selecting a source and destination.
- **Flight details:** View airline, route, departure time, duration and ticket price information.
- **Airline analysis:** Explore airline distributions and trends.
- **Airport analysis:** Identify busy airports based on flight records.
- **Interactive visualizations:** Explore data using pie, bar and line charts built with Plotly.
- **Database integration:** Retrieve flight records from a PostgreSQL database.
- **User-friendly interface:** Explore insights through an interactive Streamlit dashboard.

## Tech Stack

| Technology | Purpose |
| :--- | :--- |
| Python | Application logic and data processing |
| Streamlit | Interactive dashboard and user interface |
| PostgreSQL | Flight data storage and SQL queries |
| Plotly | Interactive data visualizations |
| Pandas | Data manipulation and analysis |
| psycopg2 | PostgreSQL connectivity |
| python-dotenv | Environment variable management |

## Data

The flight dataset contains information such as:

| Field | Description |
| :--- | :--- |
| Airline | Airline operating the flight |
| Source | Departure city or airport |
| Destination | Arrival city or airport |
| Route | Flight route |
| Departure time | Scheduled departure time |
| Duration | Flight duration |
| Price | Ticket price |

Dashboard insights reflect the records in the dataset and should not be interpreted as live flight schedules or fares.

## Application Workflow

```mermaid
flowchart LR
    A[Flight CSV dataset] --> B[(PostgreSQL)]
    B --> C[Python and SQL queries]
    C --> D[Data processing]
    D --> E[Streamlit dashboard]
    E --> F[Interactive Plotly charts]
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/umar-sayyed/AeroLens.git
cd AeroLens
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

If the repository includes a `requirements.txt` file:

```bash
python -m pip install -r requirements.txt
```

Otherwise, install the main dependencies:

```bash
python -m pip install streamlit pandas plotly psycopg2-binary python-dotenv
```

### 4. Configure PostgreSQL

- Install and start PostgreSQL.
- Create a database and a `flights` table matching the dataset schema.
- Import the flight CSV dataset into the table using pgAdmin or PostgreSQL's CSV import tools.
- Configure your database connection using environment variables.

Example `.env` configuration (adjust the variable names to match the application's database connection module):

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=aerolens
DB_USER=postgres
DB_PASSWORD=your_password
```

> Never commit your `.env` file or real database credentials to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually `http://localhost:8501`.

## Future Improvements

- Add more filters and advanced flight analytics.
- Expand the dataset and support additional flight records.
- Introduce date-based analysis and additional visualizations.
- Explore flight price prediction using machine learning.
- Deploy the dashboard with a cloud-hosted database.

## Author

**Umar Sayyed**

[![GitHub](https://img.shields.io/badge/GitHub-umar--sayyed-181717?style=flat-square&logo=github)](https://github.com/umar-sayyed)

---

If you find this project useful, consider giving the repository a star.
