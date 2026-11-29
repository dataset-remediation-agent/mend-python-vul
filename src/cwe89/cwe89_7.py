import sqlite3


def pool_query_ternary(req):
    city = req.args.get('city')
    client = sqlite3.connect('src/cwe89/customers_users.db')

    query = "SELECT * FROM Customers WHERE City = ?" if req.args.get(
        'valid') else "SELECT * FROM Customers WHERE City = 'Berlin'"

    cursor = client.cursor()
    cursor.execute(query, (city,)) if req.args.get('valid') else cursor.execute(query)
    cursor.close()
    client.close()

    return query
