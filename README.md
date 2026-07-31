# Lead Generation Agent

An AI-powered lead generation agent that finds business leads from Google Maps, extracts contact information, and exports the results into an Excel file.

## Demo

![Lead Generation Agent Demo](screenshots/demo.png)

## Final Excel File

![Final Output Excel File](screenshots/output.png)

## Features

* Accepts natural language queries
* Uses Groq LLM to extract business type and location
* Searches Google Maps using Playwright automation
* Collects multiple business leads
* Scrapes business websites for emails and phone numbers
* Stores results in Excel format

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-link>
cd lead-generation-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Playwright browser

```bash
playwright install
```

## Environment Setup

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

## Usage

Run the agent:

```bash
python main.py
```

Enter a query, for example:

```
Find software companies in Karachi
```

The agent will:

1. Extract the business category and location
2. Search Google Maps for relevant businesses
3. Collect business details
4. Scrape websites for additional contact information
5. Export the results to an Excel file

Output will be saved in:

```
output/
```

## Technologies Used

* Python
* Playwright
* Groq API
* LangChain
* OpenPyXL

## Notes

* A valid Groq API key is required.
* Playwright must be installed before running the agent.
* Results are exported in Excel format for easy analysis.
