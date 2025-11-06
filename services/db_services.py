import sqlite3

# --- CONFIG ---
DB_PATH = './finaldb.db'
TABLE_NAME = 'products'

# --- Function: Connect to DB ---
def connect_db(db_path=DB_PATH):
    return sqlite3.connect(db_path)

# --- Function: Fetch Top N Items ---
def fetch_top_items(conn, table_name=TABLE_NAME, limit=5):
    cursor = conn.cursor()
    query = f"SELECT * FROM {table_name} LIMIT {limit};"
    cursor.execute(query)
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    return [dict(zip(columns, row)) for row in rows]

def search_items(conn, keyword="" , table_name=TABLE_NAME):
    cursor = conn.cursor()
    query = f"SELECT * FROM {table_name} WHERE title LIKE ?;"
    cursor.execute(query, (f"%{keyword}%",))
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    return [dict(zip(columns, row)) for row in rows]

def categories(conn, table_name=TABLE_NAME):
    cursor = conn.cursor()
    query = f"SELECT DISTINCT category FROM {table_name};"
    cursor.execute(query)
    rows = cursor.fetchall()
    return [row[0] for row in rows]

def search_by_category(conn, table_name=TABLE_NAME, category=""):
    cursor = conn.cursor()
    query = f"SELECT * FROM {table_name} WHERE category = ?;"
    cursor.execute(query, (category,))
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    return [dict(zip(columns, row)) for row in rows]

def search_with_filters(conn, table_name=TABLE_NAME, keyword="", min_price=None, max_price=None):
    cursor = conn.cursor()
    query = f"SELECT * FROM {table_name} WHERE title LIKE ?"
    params = [f"%{keyword}%"]
    
    if min_price is not None:
        query += " AND current_price >= ?"
        params.append(min_price)
    if max_price is not None:
        query += " AND current_price <= ?"
        params.append(max_price)
    
    cursor.execute(query, tuple(params))
    columns = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    return [dict(zip(columns, row)) for row in rows]

# --- Function: Display Items ---
def display_items(items):
    print(f"\nTop {len(items)} items:\n")
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item}")