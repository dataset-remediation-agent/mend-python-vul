import sqlite3

conn = sqlite3.connect('src/cwe89/customers_users.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS Customers (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    City TEXT NOT NULL,
    Country TEXT NOT NULL
)
''')

customers_data = [
    ("Alice Johnson", "New York", "USA"),
    ("Bob Smith", "Los Angeles", "USA"),
    ("Charlie Davis", "London", "UK"),
    ("Diana Evans", "Manchester", "UK"),
    ("Eva Green", "Sydney", "Australia")
]
cursor.executemany(
    'INSERT INTO Customers (Name, City, Country) VALUES (?, ?, ?)', customers_data)

# Criação da tabela Users com campos ID, Name, Age
cursor.execute('''
CREATE TABLE IF NOT EXISTS Users (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    Age INTEGER NOT NULL
)
''')

users_data = [
    ("Alice Johnson", 34),
    ("Bob Smith", 28),
    ("Charlie Davis", 25),
    ("Diana Evans", 30),
    ("Eva Green", 42)
]
cursor.executemany('INSERT INTO Users (Name, Age) VALUES (?, ?)', users_data)

conn.commit()
conn.close()
