# 🔍 Retro Search Engine

A custom search engine version 2.0 built using **Python**, **Flask**, and **MySQL** that crawls websites, indexes their content, and allows users to search through indexed pages using a keyword-based ranking algorithm.
# check out the website: http://127.0.0.1:5000
## Features

- Crawl and index websites
- Store indexed pages in MySQL
- Clean and preprocess webpage text
- Remove unnecessary characters and stop words
- Calculate word frequency
- Rank search results by keyword frequency
- Fast search using Flask
- Search statistics (result count and search time)
- Responsive user interface

## Technologies Used

- Python 3
- Flask
- MySQL
- BeautifulSoup
- Requests
- HTML
- CSS

## Project Structure

```
Retro-Search-Engine/
│
├── backend/
│   ├── app.py
│   └── search.py
│
├── crawler/
│   ├── crawler.py
│   └── text_processor.py
│
├── database/
│   └── database_connection.py
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/retro-search-engine.git
```

### 2. Open the project

```bash
cd retro-search-engine
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

Create a database named:

```
retro_search_engine
```

Update your MySQL username and password inside:

```
database/database_connection.py
```

### 7. Crawl websites

```bash
python crawler/crawler.py
```

### 8. Start the Flask application

```bash
python backend/app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

## Future Enhancements

- Automatic link crawling
- Multi-keyword search
- TF-IDF / BM25 ranking
- Pagination
- Search history
- Advanced filtering

## Author

**NagaDeekshitha D K**