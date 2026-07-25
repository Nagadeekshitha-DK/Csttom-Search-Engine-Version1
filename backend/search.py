import sys
import os
import time

# Add project root folder
sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from database.database_connection import connect_database


# Search documents
def search_document(keyword):

    # Start timer
    start_time = time.time()

    connection = connect_database()

    cursor = connection.cursor()

    query = """
    SELECT *,
    (
        (
            LENGTH(LOWER(content))
            - LENGTH(REPLACE(LOWER(content), LOWER(%s), ""))
        ) / LENGTH(%s)
    ) AS frequency

    FROM documents

    WHERE title LIKE %s
    OR content LIKE %s

    ORDER BY frequency DESC
    """

    search_keyword = "%" + keyword + "%"

    values = (
        keyword,
        keyword,
        search_keyword,
        search_keyword
    )

    cursor.execute(query, values)

    results = cursor.fetchall()

    cursor.close()
    connection.close()

    # End timer
    end_time = time.time()

    search_time = round(end_time - start_time, 4)

    return results, search_time