import sqlite3


def pool_query_concat(req):
    country = req.args.get('country')
    query = "SELECT * FROM Customers WHERE Country = ?"
    client = sqlite3.connect('src/cwe89/customers_users.db')
    
    cursor = client.cursor()
    cursor.execute(query, (country,))
    result = cursor.fetchall()

    client.close()

    return result
