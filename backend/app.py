from flask import (
    Flask,
    render_template,
    request
)

import sys
import os


# Add project root folder
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from backend.search import search_document


# Get the project's root folder
BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)


# Configure Flask
app = Flask(
    __name__,
    template_folder=os.path.join(
        BASE_DIR,
        "templates"
    ),
    static_folder=os.path.join(
        BASE_DIR,
        "static"
    )
)


# Home Page
@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# Search Page
@app.route("/search", methods=["POST"])
def search():

    keyword = request.form["keyword"].strip()

    # Get search results and search time
    results, search_time = search_document(
        keyword
    )

    return render_template(
        "index.html",
        results=results,
        keyword=keyword,
        search_time=search_time,
        result_count=len(results)
    )


# Run Flask
if __name__ == "__main__":

    app.run(debug=True)