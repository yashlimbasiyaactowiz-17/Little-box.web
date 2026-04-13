import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="littlebox"
    )


# ---------------- PAGES ----------------
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pages (
        id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(255),
        url VARCHAR(255) UNIQUE,
        status VARCHAR(50) DEFAULT 'pending'
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()


def insert_page(title, url):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT IGNORE INTO pages (title, url)
    VALUES (%s, %s)
    """, (title, url))

    conn.commit()
    cursor.close()
    conn.close()


def getURLpending(LIMIT=None):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT url, title FROM pages WHERE status='pending'"

    if LIMIT:
        query += f" LIMIT {LIMIT}"

    cursor.execute(query)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows


# ---------------- PRODUCT URL TABLE ----------------
def create_product_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS product_urls (
        id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(255),
        url VARCHAR(255) UNIQUE,
        status VARCHAR(50) DEFAULT 'pending'
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()


def insert_product(title, url):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT IGNORE INTO product_urls (title, url)
    VALUES (%s, %s)
    """, (title, url))

    conn.commit()
    cursor.close()
    conn.close()


def insert_product_batch(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executemany("""
    INSERT IGNORE INTO product_urls (title, url)
    VALUES (%s, %s)
    """, data)

    conn.commit()
    cursor.close()
    conn.close()


def getURLproduct(LIMIT=None):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT url FROM product_urls WHERE status='pending'"

    if LIMIT:
        query += f" LIMIT {LIMIT}"

    cursor.execute(query)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [row[0] for row in rows]


def update_product_status(url):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE product_urls SET status='done' WHERE url=%s
    """, (url,))

    conn.commit()
    cursor.close()
    conn.close()


# ---------------- PRODUCT DETAILS TABLE ----------------
def create_product_details_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS product_details (
        id INT AUTO_INCREMENT PRIMARY KEY,
        url TEXT,
        name TEXT,
        sku_id VARCHAR(100),
        price VARCHAR(50),
        rating VARCHAR(50),
        description LONGTEXT,
        size TEXT,
        color TEXT,
        specification JSON
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()


def insert_product_details_batch(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executemany("""
    INSERT INTO product_details
    (url, name, sku_id, price, rating, description, size, color, specification)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, data)

    conn.commit()
    cursor.close()
    conn.close()