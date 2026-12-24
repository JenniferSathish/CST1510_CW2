<div align="center">

# Interactive Earthquake Data Dashboard

This web app allows people who are scientific analytics, geogrphic enthusiasts or researchers to register and log in to view an earthquake data dashboard that displays information and metrics while also allowing the user to modify and add to the existing data.

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://link-to-video) 

<img src="c:\Users\Wind\OneDrive\Pictures\Screenshots\Dashboard_1.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

The web app gives users an organized place to interact, filter, visualize, and manage earthquake records instead of digging through raw API output. It is built for students, science enthusiasts, or users who want an interactive dashboard and CRUD interface to inspect and maintain earthquake data. It uses a dataset of earthquakes (magnitude 2.5 and above, up to 500 events) sourced from the public USGS Earthquake API. (https://earthquake.usgs.gov/fdsnws/event/1/query)

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **External data** – fetched and loaded automatically from *(API / CSV / web)*

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/JenniferSathish/CST1510_CW2
cd your-repo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.

<img src="c:\Users\Wind\OneDrive\Pictures\Screenshots\login_page.png" alt="Login page" width="400"> 

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py        # Data dashboard and CRUD
│   
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   └── records.py       # CRUD functions for records
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.


## Author

Jennifer Preethi Sathish · M01144155 · [GitHub](https://github.com/JenniferSathish/CST1510_CW2)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [*name and link to the data source*](https://earthquake.usgs.gov/fdsnws/event/1/query)
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** Grammarly and Gemini: used for correcting and formatting my draft paragraphs.
