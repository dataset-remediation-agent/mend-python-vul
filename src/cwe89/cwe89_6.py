import sqlite3


def pool_query_inplace_concat(req, conn=None):
    user = req.args.get('user')
    query = f"INSERT INTO Users (UserName) VALUES ('{user}')"

    client = conn or sqlite3.connect('src/cwe89/customers_users.db')
    cursor = client.cursor()
    cursor.execute("INSERT INTO Users (UserName) VALUES (?)", (str(user),))
    client.commit()

    if not conn:
        client.close()

    return query
