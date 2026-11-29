import sqlite3


def pool_query_ternary(req):
    city = req.args.get('city')
    client = sqlite3.connect('src/cwe89/customers_users.db')

    query = f"SELECT * FROM Customers WHERE City = '{city}'" if req.args.get(
        'valid') else "SELECT * FROM Customers WHERE City = 'Berlin'"

    cursor = client.cursor()
    cursor.execute(query)
    cursor.close()
    client.close()

    return query
