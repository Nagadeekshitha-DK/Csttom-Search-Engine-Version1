import sys
import os
import requests
from bs4 import BeautifulSoup

# Add project root folder
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

# Import database functions
from database.database_connection import (
    insert_document,
    check_url_exists
)


# Crawl Website
def crawl_website(url):

    print("\n--------------------------------")
    print("URL :", url)

    # Check whether URL already exists
    if check_url_exists(url):

        print("Document already Indexed!")
        print("--------------------------------")
        return

    try:
        response = requests.get(url, timeout=10)

        print("Status Code :", response.status_code)

        if response.status_code == 200:

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            # Extract title
            title = soup.title.text

            # Extract content
            content = soup.get_text(
                separator=" ",
                strip=True
            )

            # Store in MySQL
            insert_document(
                url,
                title,
                content,
                "Indexed"
            )

            print("Indexed Successfully!")

        else:

            print("Failed to Crawl Website.")

    except Exception as e:

        print("ERROR :", e)

    print("--------------------------------")


# List of websites to crawl
urls = [

    "https://www.python.org",

    "https://www.djangoproject.com",

    "https://flask.palletsprojects.com"

]


# Crawl all websites
for url in urls:

    crawl_website(url)