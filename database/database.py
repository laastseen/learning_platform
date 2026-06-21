import os
import sqlite3
from pathlib import Path

DB_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = DB_DIR / 'learning_platform.db'
SCHEMA_PATH = DB_DIR / 'schema.sql'


class SQLiteCursor:
    """Обёртка над cursor: pyodbc принимает args по отдельности, sqlite3 — кортежом."""

    def __init__(self, cursor):
        self._cursor = cursor

    def execute(self, sql, *args):
        if not args:
            return self._cursor.execute(sql)
        if len(args) == 1 and isinstance(args[0], (tuple, list, dict)):
            params = args[0]
        else:
            params = args
        return self._cursor.execute(sql, params)

    def fetchone(self):
        return self._cursor.fetchone()

    def fetchall(self):
        return self._cursor.fetchall()

    @property
    def lastrowid(self):
        return self._cursor.lastrowid

    def __getattr__(self, name):
        return getattr(self._cursor, name)


class SQLiteConnection:
    def __init__(self, conn):
        self._conn = conn

    def cursor(self):
        return SQLiteCursor(self._conn.cursor())

    def commit(self):
        self._conn.commit()

    def rollback(self):
        self._conn.rollback()

    def close(self):
        self._conn.close()


def get_db_path():
    return os.environ.get('DATABASE_PATH', str(DEFAULT_DB_PATH))


def get_db_connection():
    try:
        conn = sqlite3.connect(get_db_path())
        conn.row_factory = sqlite3.Row
        conn.execute('PRAGMA foreign_keys = ON')
        return SQLiteConnection(conn)
    except Exception as e:
        print(f"DB connection error: {e}")
        return None


def _create_schema(conn: sqlite3.Connection):
    if SCHEMA_PATH.exists():
        conn.executescript(SCHEMA_PATH.read_text(encoding='utf-8'))


def init_db():
    db_path = Path(get_db_path())
    db_path.parent.mkdir(parents=True, exist_ok=True)

    if db_path.exists():
        conn = sqlite3.connect(db_path)
        try:
            conn.execute('SELECT 1 FROM users LIMIT 1')
            conn.close()
            return
        except sqlite3.OperationalError:
            conn.close()

    conn = sqlite3.connect(db_path)
    conn.execute('PRAGMA foreign_keys = OFF')
    _create_schema(conn)
    from database.seed_demo import seed_data
    seed_data(conn)
    conn.commit()
    conn.close()
    print(f"OK: database initialized: {db_path}")


def reset_db():
    from database.seed_demo import reset_database
    path = reset_database(Path(get_db_path()))
    print(f"OK: database reset: {path}")


def test_connection():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT user_id, username FROM users")
        users = cursor.fetchall()
        print(f"Users found: {len(users)}")
        for user in users:
            print(f" - ID: {user[0]}, name: {user[1]}")
        conn.close()
    else:
        print("Could not connect to DB")


if __name__ == "__main__":
    init_db()
    test_connection()
