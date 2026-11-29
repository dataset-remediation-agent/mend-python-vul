import sqlite3


def pool_query(req):
    city = req.args.get('city')
    query = f"SELECT * FROM Customers WHERE City = '{city}'"
    client = sqlite3.connect('src/cwe89/customers_users.db')

    cursor = client.cursor()
    cursor.execute(query)
    result = cursor.fetchall()

    client.close()

    return result
