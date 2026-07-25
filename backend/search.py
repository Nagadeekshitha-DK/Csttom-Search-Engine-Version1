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

from database.database_connection import connect_database


# Search documents
def search_document(keyword):

    connection = connect_database()

    cursor = connection.cursor()

    query = """
    SELECT *
    FROM documents
    WHERE title LIKE %s
    OR content LIKE %s
    """

    search_keyword = "%" + keyword + "%"

    values = (
        search_keyword,
        search_keyword
    )

    cursor.execute(query, values)

    results = cursor.fetchall()

    cursor.close()
    connection.close()

    return results