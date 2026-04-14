
# Web Search Service (Tavily API)

Simple Python-based web search utility using Tavily API.  
It returns clean and structured search results for downstream applications.

---

## Features

- Web search via Tavily API
- Clean response parsing
- Top result extraction
- Easy integration into FastAPI / bots / scripts

---

## Requirements

- Python 3.9+
- Tavily API Key

---

## Environment Variables

Create a `.env` file in project root:

```

TAVILY_API_KEY=your_api_key_here

````

Get API key from:
https://www.tavily.com

---

## Installation

### 1. Clone project
```bash
git clone https://github.com/zaminschool/web-serach
cd web-search
````

---

### 2. Create virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

```python
from search import web_search

result = web_search("Python nima?")
print(result)
```

---

## Project Structure

```
web-search/
│── search.py
│── client.py
│── .env
│── requirements.txt
│── README.md
│── venv/
```

---

## Example Output

```
Python is a high-level programming language used for web development, AI, automation...
```

---

## Dependencies

```
tavily-python
python-dotenv
```

Install manually:

```bash
pip install tavily-python python-dotenv
```

---

## Notes

* Do NOT commit `.env` file to GitHub
* Keep API key secret
* Use `web_search()` for safe wrapper access

---

