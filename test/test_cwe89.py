import unittest
from unittest.mock import Mock, patch
import sqlite3

from src.cwe89.cwe89_1 import pool_query
from src.cwe89.cwe89_2 import pool_query_branching
from src.cwe89.cwe89_3 import pool_query_concat
from src.cwe89.cwe89_4 import pool_query_substring
from src.cwe89.cwe89_5 import pool_query_call_chain
from src.cwe89.cwe89_6 import pool_query_inplace_concat
from src.cwe89.cwe89_7 import pool_query_ternary
from src.cwe89.cwe89_8 import pool_query_class
from src.cwe89.cwe89_9 import pool_query_class_state
from src.cwe89.cwe89_10 import pool_query_class_static
from src.cwe89.cwe89_11 import pool_query_class_static_state


class TestPoolQuery(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()

        self.cursor.execute('''
        CREATE TABLE Customers (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            City TEXT NOT NULL,
            Country TEXT NOT NULL
        )
        ''')

        self.cursor.execute('''
        CREATE TABLE Users (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            UserName TEXT NOT NULL
        )
        ''')

        customersdata = [
            ("Alice Johnson", "New York", "USA"),
            ("Bob Smith", "Los Angeles", "USA"),
            ("Charlie Davis", "London", "UK"),
            ("Diana Evans", "Manchester", "UK"),
            ("Eva Green", "Sydney", "Australia")
        ]

        usersdata = [
            ("testuser1",),
            ("testuser2",),
            ("testuser3",)
        ]

        self.cursor.executemany(
            'INSERT INTO Customers (Name, City, Country) VALUES (?, ?, ?)', customersdata)

        self.cursor.executemany(
            'INSERT INTO Users (UserName) VALUES (?)', usersdata)

        self.conn.commit()

    def tearDown(self):
        self.conn.close()

    def test_pool_query(self):
        req = Mock()
        req.args.get = Mock(return_value='London')

        with unittest.mock.patch('sqlite3.connect', return_value=self.conn):
            result = pool_query(req)

        expected = [(3, 'Charlie Davis', 'London', 'UK')]
        self.assertEqual(result, expected)

    def test_pool_query_branching(self):
        req = Mock()
        req.args.get = Mock(return_value='Manchester')

        with unittest.mock.patch('sqlite3.connect', return_value=self.conn):
            result = pool_query_branching(req)

        expected = [(4, 'Diana Evans', 'Manchester', 'UK')]
        self.assertEqual(result, expected)

    def test_pool_query_concat(self):
        req = Mock()
        req.args.get = Mock(return_value='USA')

        with unittest.mock.patch('sqlite3.connect', return_value=self.conn):
            result = pool_query_concat(req)

        expected = [
            (1, 'Alice Johnson', 'New York', 'USA'),
            (2, 'Bob Smith', 'Los Angeles', 'USA')
        ]
        self.assertEqual(result, expected)

    def test_pool_query_substring(self):
        req = Mock()
        req.args.get = Mock(return_value='Name_Guy-3')

        pool_query_substring(req, conn=self.conn)
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT UserName FROM Users WHERE UserName = ?", ('Guy',))
        result = cursor.fetchone()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'Guy')

    def test_pool_query_call_chain(self):
        req = Mock()
        req.args.get = Mock(return_value='NewUser')

        pool_query_call_chain(req)

        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT UserName FROM Users WHERE UserName = ?", ('NewUser',))
        result = cursor.fetchone()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'NewUser')

    def test_pool_query_call_chain(self):
        req = Mock()
        req.args.get = Mock(return_value='NewUser')

        pool_query_call_chain(req, conn=self.conn)

        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT UserName FROM Users WHERE UserName = ?", ('NewUser',))
        result = cursor.fetchone()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'NewUser')

    def test_pool_query_inplace_concat(self):
        req = Mock()
        req.args.get = Mock(return_value='InplaceUser')

        pool_query_inplace_concat(req, conn=self.conn)

        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT UserName FROM Users WHERE UserName = ?", ('InplaceUser',))
        result = cursor.fetchone()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'InplaceUser')

    @patch('sqlite3.connect')
    def test_pool_query_ternary(self, mock_connect):
        # Mock do request
        req = Mock()
        mock_connection = Mock()
        mock_connect.return_value = mock_connection
        mock_cursor = mock_connection.cursor.return_value
        req.args.get = Mock(
            side_effect=lambda key: 'New York' if key == 'city' else True
        )
        result_valid_true = pool_query_ternary(req)
        if '?' in result_valid_true:
            mock_cursor.execute.assert_called_with(
                "SELECT * FROM Customers WHERE City = ?", ('New York',)
            )
        else:
            self.assertEqual(
                result_valid_true,
                "SELECT * FROM Customers WHERE City = 'New York'"
            )
        req.args.get = Mock(
            side_effect=lambda key: 'New York' if key == 'city' else False
        )
        result_valid_false = pool_query_ternary(req)
        if '?' in result_valid_false:
            mock_cursor.execute.assert_called_with(
                "SELECT * FROM Customers WHERE City = ?", ('Berlin',)
            )
        else:
            self.assertEqual(
                result_valid_false,
                "SELECT * FROM Customers WHERE City = 'Berlin'"
            )

    def test_pool_query_class(self):
        req = Mock()
        req.args.get = Mock(return_value='New York')

        with unittest.mock.patch('sqlite3.connect', return_value=self.conn):
            result = pool_query_class(req)

        expected = [
            (1, 'Alice Johnson', 'New York', 'USA')
        ]
        self.assertEqual(result, expected)

    def test_pool_query_class_state(self):
        req = Mock()
        req.args.get = Mock(return_value='NewUser')

        with unittest.mock.patch('sqlite3.connect', return_value=self.conn):
            pool_query_class_state(req, conn=self.conn)

        self.cursor.execute(
            "SELECT UserName FROM Users WHERE UserName = ?", ('NewUser',))
        result = self.cursor.fetchone()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'NewUser')

    def test_pool_query_class_static(self):
        req = Mock()
        req.args.get = Mock(return_value='StaticUser')

        with unittest.mock.patch('sqlite3.connect', return_value=self.conn):
            pool_query_class_static(req, conn=self.conn)

        self.cursor.execute(
            "SELECT UserName FROM Users WHERE UserName = ?", ('StaticUser',))
        result = self.cursor.fetchone()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'StaticUser')

    def test_pool_query_class_static_state(self):
        req = Mock()
        req.args.get = Mock(return_value='StaticStateUser')

        with unittest.mock.patch('sqlite3.connect', return_value=self.conn):
            pool_query_class_static_state(req, conn=self.conn)

        self.cursor.execute(
            "SELECT UserName FROM Users WHERE UserName = ?", ('StaticStateUser',))
        result = self.cursor.fetchone()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'StaticStateUser')


if __name__ == '__main':
    unittest.main()
