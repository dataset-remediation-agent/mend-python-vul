import sqlite3


def pool_query_branching(req):
    city = req.args.get('city')
    client = sqlite3.connect('src/cwe89/customers_users.db')

    cursor = client.cursor()
    if req.args.get('valid'):
        query = "SELECT * FROM Customers WHERE City = ?"
        params = (city,)
        :
        query = "SELECT * FROM Customers WHERE City = 'Haifa'"
        params = ()
        
        or.execute(query, params)
    result = cursor.fetchall()

    client.close()

    return result
