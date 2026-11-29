import sqlite3


def pool_query_substring(req, conn=None):
    user = req.args.get('user')
    user = user[user.index("_") + 1:user.index("-")]
    query = "INSERT INTO Users (UserName) VALUES (?)"
    
    client = conn or sqlite3.connect('src/cwe89/customers_users.db')
    cursor = client.cursor()
    cursor.execute(query, (user,))
    client.commit()

    if not conn:
        client.close()

    return query
