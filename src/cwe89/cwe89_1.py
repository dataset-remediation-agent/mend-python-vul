import sqlite3


def pool_query(req):
    city = req.args.get('city')
    query = "SELECT * FROM Customers WHERE City = ?"
    client = sqlite3.connect('src/cwe89/customers_users.db')
    
    cursor = client.cursor()
    cursor.execute(query, (city,))
    result = cursor.fetchall()

    client.close()

    return result
