import sqlite3


def pool_query_call_chain(req, conn=None):
    user = req.args.get('user')
    query = "INSERT INTO Users (UserName) VALUES (?)"
    return inner_call((query, (user,)), conn=conn)


    def inner_call(query_with_params, conn=None):
        client = conn or sqlite3.connect('src/cwe89/customers_users.db')
        cursor = client.cursor()
        query, params = query_with_params
        cursor.execute(query, params)
    client.commit()

    if not conn:
        client.close()

    return query
