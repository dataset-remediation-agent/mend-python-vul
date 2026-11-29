import sqlite3


class InnerClass:
    def __init__(self, user):
        self.user = user

    def class_function(self, conn=None):
        client = conn or sqlite3.connect('src/cwe89/customers_users.db')
        query = "INSERT INTO Users (UserName) VALUES (?)"
        
        cursor = client.cursor()
        cursor.execute(query, (self.user,))
        client.commit()

        if not conn:
            cursor.close()
            client.close()

        return query


def pool_query_class_state(req, conn=None):
    user = req.args.get('user')
    cl = InnerClass(user)
    return cl.class_function(conn=conn)
