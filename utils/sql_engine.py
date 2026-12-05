


import sqlite3
import pandas as pd


def execute_sql_query(df, query):

    # ------------------------------------------
    # INPUT VALIDATION
    # ------------------------------------------

    if df is None:
        return "Please upload a dataset first."

    if df.empty:
        return "The dataset is empty. Please upload valid data."

    if not isinstance(query, str) or not query.strip():
        return "Please enter a valid SQL query."

    query = query.strip().rstrip(";").strip()

    # ------------------------------------------
    # SQL SECURITY VALIDATION
    # ------------------------------------------

    if not query.lower().startswith(("select", "with")):
        return "Security Error: Only SELECT queries are allowed."

    if ";" in query:
        return "Security Error: Multiple SQL statements are not allowed."

    connection = None

    try:

        connection = sqlite3.connect(":memory:")

        # Load dataset
        df.to_sql(
            "dataset",
            connection,
            index=False,
            if_exists="replace"
        )

        # Allowed SQLite operations
        allowed_actions = {
            sqlite3.SQLITE_SELECT,
            sqlite3.SQLITE_READ,
            sqlite3.SQLITE_FUNCTION,
        }

        if hasattr(sqlite3, "SQLITE_RECURSIVE"):
            allowed_actions.add(sqlite3.SQLITE_RECURSIVE)

        # SQL Authorizer
        def authorizer(action, arg1, arg2, database, source):

            if action in allowed_actions:

                if action == sqlite3.SQLITE_READ:

                    if arg1 != "dataset":
                        return sqlite3.SQLITE_DENY

                return sqlite3.SQLITE_OK

            return sqlite3.SQLITE_DENY

        connection.set_authorizer(authorizer)

        # Execute SQL
        result = pd.read_sql_query(
            query,
            connection
        )

        # Empty result handling
        if result.empty:
            return "Query executed successfully, but no records were found."

        return result

    # ------------------------------------------
    # SQL ERROR HANDLING
    # ------------------------------------------

    except sqlite3.OperationalError as e:

        return f"SQL Execution Error: {str(e)}"

    except sqlite3.DatabaseError as e:

        return f"Database Error: {str(e)}"

    except pd.errors.DatabaseError as e:

        return f"Data Processing Error: {str(e)}"

    except Exception as e:

        return f"Unexpected SQL Error: {str(e)}"

    finally:

        if connection is not None:
            connection.close()
