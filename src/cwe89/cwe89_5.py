import sqlite3


def pool_query_call_chain(req, conn=None):
    user = req.args.get('user')
    query = f"INSERT INTO Users (UserName) VALUES ('{user}')"
    return inner_call(query, conn=conn)


def inner_call(query, conn=None):
    client = conn or sqlite3.connect('src/cwe89/customers_users.db')
    cursor = client.cursor()
    cursor.execute(query)
    client.commit()

    if not conn:
        client.close()

    return query
