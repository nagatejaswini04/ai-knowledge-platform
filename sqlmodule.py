import sqlite3

class SQLModule:
    def __init__(self):
        self.conn = sqlite3.connect(":memory:")

    def load_dataframe(self, df):
        df.to_sql("data", self.conn, if_exists="replace", index=False)

    def query(self, query):
        cursor = self.conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()