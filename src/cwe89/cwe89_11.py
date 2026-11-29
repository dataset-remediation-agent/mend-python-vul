import sqlite3


class InnerClass:
    user = None

    @staticmethod
    def static_function(conn=None):
        client = conn or sqlite3.connect('src/cwe89/customers_users.db')
        query = f"INSERT INTO Users (UserName) VALUES ('{InnerClass.user}')"

        cursor = client.cursor()
        cursor.execute(query)
        client.commit()

        if not conn:
            cursor.close()
            client.close()

        return query


def pool_query_class_static_state(req, conn=None):
    InnerClass.user = req.args.get('user')
    return InnerClass.static_function(conn=conn)
