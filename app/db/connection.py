import sqlite3

class Connection:
    def __init__(self):
        self.conn = sqlite3.connect('data/database.sqlite')
        self.conn.row_factory = sqlite3.Row
    def get_connection(self):
        return self.conn
    def close(self):
        self.conn.close()