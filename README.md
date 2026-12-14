🌍 Country Data Pipeline

An end-to-end Python data engineering project that scrapes information about the first 20 countries from Scrape This Site, stores the data in an SQLite database, provides REST APIs using FastAPI, and exports data into CSV and visualization formats.

🚀 Project Overview

The Country Data Pipeline automates the process of collecting, storing, managing, and analyzing country data.

The project includes:

Web scraping using Python.
Data storage using SQLite.
REST API development using FastAPI.
CRUD operations for country records.
Data extraction using Python requests.
CSV export using Pandas.
Population vs. Area visualization using Matplotlib.
✨ Features
Scrapes the first 20 countries from the source website.
Extracts country name, capital, population, area, and other available details.
Stores country records in an SQLite database.
Prevents duplicate country records using country name as the primary key.
Provides REST API endpoints for CRUD operations.
Exports country information into a CSV file.
Generates a population-versus-area scatter plot.
Includes automated unit tests.
🛠️ Technologies Used
Technology	Purpose
Python 3.10	Programming Language
BeautifulSoup	Web Scraping
Requests	HTTP Requests
SQLite	Database
FastAPI	REST API Development
Uvicorn	API Server
Pandas	Data Processing
Matplotlib	Data Visualization
Unittest	Testing
📁 Project Structure
text
Country-Data-Pipeline/
│
├── country_scraper.py
├── api.py
├── client.py
├── countries.db
├── requirements.txt
│
├── tests/
│   └── test_*.py
│
├── exported_countries.csv
├── population_vs_area.png
│
└── README.md

⚙️ Installation and Setup (Windows)
Step 1: Install Python

Download and install Python 3.10:

https://www.python.org/downloads/

Verify the installation:

powershell
py -3.10 --version

Step 2: Clone the Repository
powershell
git clone https://github.com/your-username/Country-Data-Pipeline.git


Navigate into the project directory:

powershell
cd Country-Data-Pipeline

Step 3: Create a Virtual Environment
powershell
py -3.10 -m venv .venv

Step 4: Activate the Virtual Environment
powershell
.\.venv\Scripts\Activate.ps1


If PowerShell blocks activation, use Python directly:

powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

Step 5: Install Dependencies
powershell
python -m pip install -r requirements.txt

▶️ How to Run the Project
Step 1: Run the Web Scraper
powershell
python country_scraper.py


This script:

Connects to the source website.
Scrapes the first 20 country records.
Extracts the required information.
Creates or updates the SQLite database.
Inserts the scraped records into the database.

The database file generated is:

countries.db

Step 2: Start the FastAPI Server
powershell
python -m uvicorn api:app --reload


The API server runs at:

http://127.0.0.1:8000

Step 3: Explore API Documentation

Open the following URL in your browser:

http://127.0.0.1:8000/docs

FastAPI provides interactive Swagger documentation to test the API endpoints.

🔗 API Endpoints
HTTP Method	Endpoint	Description
GET	/countries	Retrieve all countries
GET	/countries/{country_name}	Retrieve a specific country
POST	/countries	Add a new country
PUT	/countries/{country_name}	Update country details
DELETE	/countries/{country_name}	Delete a country
CRUD Operations

The database manager provides the following methods:

create_country() – Creates a new country record.
get_countries() – Retrieves all country records.
get_country() – Retrieves an individual country.
update_country() – Updates country information.
delete_country() – Deletes a country record.
📊 Generate CSV and Visualization

Keep the FastAPI server running.

Open a second PowerShell terminal in the project directory and activate the virtual environment if needed.

Run:

powershell
python client.py


The client retrieves country data through the API, displays it as a Pandas DataFrame, and generates the following files:

1. CSV Export

exported_countries.csv

Contains the exported country records.

2. Data Visualization

population_vs_area.png

Displays a scatter plot comparing country population and geographical area.

🧪 Run Unit Tests

Execute the following command:

powershell
python -m unittest discover -s tests -v


This discovers and executes the unit tests in the tests directory.

📦 Generated Files
File	Description
countries.db	SQLite database
exported_countries.csv	Exported country data
population_vs_area.png	Population vs. area scatter plot
🔄 Project Workflow
Extract country information from the website.
Process and clean the scraped information.
Store country records in SQLite.
Expose country data through FastAPI.
Retrieve data using the Python client.
Export data into CSV format.
Generate a scatter plot using Matplotlib.
Execute unit tests to validate functionality.
🔮 Future Enhancements
Schedule automated data scraping.
Add more countries and additional data sources.
Implement advanced data validation.
Add interactive data visualizations.
Deploy the FastAPI application to a cloud platform.
Add authentication and authorization.
👨‍💻 Author

Your Name

Nivas Bidave

📄 License

This project is intended for educational and learning purposes.

⭐ If you find this project useful, please consider giving the repository a star!
