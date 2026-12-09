import sqlite3


def pool_query_inplace_concat(req, conn=None):
    user = req.args.get('user')
    query = "INSERT INTO Users (UserName) VALUES (?)"

    client = conn or sqlite3.connect('src/cwe89/customers_users.db')
    cursor = client.cursor()
    cursor.execute(query, (str(user),))
    client.commit()

    if not conn:
        client.close()

    return query
