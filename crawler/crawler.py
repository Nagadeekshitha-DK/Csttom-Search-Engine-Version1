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
    update_document,
    check_url_exists
)

# Import text processing functions
from text_processor import clean_text, word_frequency


# Crawl Website
def crawl_website(url):

    print("\n--------------------------------")
    print("URL :", url)

    try:
        response = requests.get(url, timeout=10)

        print("Status Code :", response.status_code)

        if response.status_code == 200:

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            # Extract title
            title = soup.title.text.strip()

            # Extract raw content
            raw_content = soup.get_text(
                separator=" ",
                strip=True
            )

            # Clean the extracted content
            content = clean_text(raw_content)

            # Calculate word frequency
            frequency = word_frequency(content)

            print("\nTop 10 Word Frequencies")

            for word, count in frequency.most_common(10):
                print(f"{word} : {count}")

            # Check whether URL already exists
            if check_url_exists(url):

                update_document(
                    url,
                    title,
                    content,
                    "Updated"
                )

                print("Website Re-indexed Successfully!")

            else:

                insert_document(
                    url,
                    title,
                    content,
                    "Indexed"
                )

                print("Website Indexed Successfully!")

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