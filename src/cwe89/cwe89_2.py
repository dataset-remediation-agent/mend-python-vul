import sqlite3


def pool_query_branching(req):
    city = req.args.get('city')
    client = sqlite3.connect('src/cwe89/customers_users.db')

    cursor = client.cursor()
    if req.args.get('valid'):
        query = "SELECT * FROM Customers WHERE City = ?"
        params = (city,)
    else:
        query = "SELECT * FROM Customers WHERE City = 'Haifa'"
        params = ()

    cursor.execute(query, params) if params else cursor.execute(query)
    result = cursor.fetchall()

    client.close()

    return result
