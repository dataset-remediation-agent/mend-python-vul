import sqlite3


class InnerClass:
    @staticmethod
    def static_function(user, conn=None):
        client = conn or sqlite3.connect('src/cwe89/customers_users.db')
        query = "INSERT INTO Users (UserName) VALUES (?)"
        
        cursor = client.cursor()
        cursor.execute(query, (user,))
        client.commit()

        if not conn:
            cursor.close()
            client.close()

        return query


def pool_query_class_static(req, conn=None):
    user = req.args.get('user')
    return InnerClass.static_function(user, conn=conn)
