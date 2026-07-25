# 🔍 Retro Search Engine (Version 1)

A simple search engine built using Python, Flask, MySQL, BeautifulSoup, HTML, and CSS. This project crawls websites, stores their content in a MySQL database, and allows users to search indexed content through a web interface.
# chaeck out the project: http://127.0.0.1:5000/
---

## 🚀 Features

- Website Crawling
- Multiple Website Indexing
- MySQL Database Integration
- Duplicate URL Detection
- Keyword-Based Search
- Flask Backend
- Responsive HTML & CSS Frontend
- Clickable Search Results
- No Results Handling

---

## 🛠️ Tech Stack

- Python
- Flask
- MySQL
- BeautifulSoup4
- Requests
- HTML5
- CSS3

---

## 📂 Project Structure

```
Custom-Search-Engine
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
│   ├── database_connection.py
│   └── schema.sql
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Retro-Search-Engine.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure MySQL

1. Create the database

```sql
CREATE DATABASE retro_search_engine;
```

2. Run the SQL script from `schema.sql`.

### Crawl Websites

```bash
python crawler/crawler.py
```

### Run the Flask Application

```bash
python backend/app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📸 Screenshots

Add screenshots here.

Example:

- Home Page
- Search Results
- No Results Found

---

## 📌 Version 1 Completed

### Completed Modules

- MySQL Connection
- Database Design
- Website Crawler
- Multiple Website Crawling
- Duplicate URL Checking
- Search Functionality
- Flask Backend
- HTML & CSS Frontend
- Search Result Display
- End-to-End Testing

---

## 🔮 Future Enhancements

- Search Ranking Algorithm
- TF-IDF Based Ranking
- Stop Word Removal
- Stemming
- Pagination
- Advanced Text Processing
- Snippet Generation
- Search History
- Admin Dashboard

---

## 👩‍💻 Author

**Nagadeekshitha D K**
