
from database_operations import get_connection

connection = get_connection()

try:

    cursor = connection.cursor()

    cursor.execute(
        "PRAGMA table_info(recommendation_results)"
    )

    existing_columns = [
        column[1] for column in cursor.fetchall()
    ]

    new_columns = {
        "rule_id": "INTEGER",
        "match_type": "TEXT",
        "explanation_json": "TEXT"
    }

    for column_name, data_type in new_columns.items():

        if column_name not in existing_columns:

            cursor.execute(f"""
                ALTER TABLE recommendation_results
                ADD COLUMN {column_name} {data_type}
            """)

            print("Column added:", column_name)

        else:

            print("Column already exists:", column_name)

    connection.commit()

    print("\nDATABASE UPGRADE SUCCESSFUL!")

except Exception as error:

    connection.rollback()

    print("Error:", error)

finally:

    connection.close()
