import sqlite3


class InnerClass:
    def class_function(self, city):
        client = sqlite3.connect('src/cwe89/customers_users.db')
        query = "SELECT * FROM Customers WHERE City = ?"
        
        cursor = client.cursor()
        cursor.execute(query, (city,))
        result = cursor.fetchall()
        cursor.close()
        client.close()

        return result


def pool_query_class(req):
    city = req.args.get('city')
    cl = InnerClass()
    return cl.class_function(city)
