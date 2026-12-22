import sqlite3

conn = sqlite3.connect('shop.db')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("DROP TABLE IF EXISTS orders")
cursor.execute("DROP TABLE IF EXISTS products")

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        total INTEGER,
        date TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        category TEXT
    )
''')

cursor.execute("INSERT INTO users (name, email) VALUES (?,?)", ('wing-ambassador', 'wing@ambassador.com'))
cursor.execute("INSERT INTO users (name, email) VALUES (?,?)", ('always nice', 'always@nice.com'))
cursor.execute("INSERT INTO users (name, email) VALUES (?,?)", ('brain', 'brain@work.com'))

cursor.execute("INSERT INTO orders (user_id, total, date) VALUES (?,?,?)", (1, 5, '2025-10-05'))
cursor.execute("INSERT INTO orders (user_id, total, date) VALUES (?,?,?)", (1, 15, '2025-10-10'))
cursor.execute("INSERT INTO orders (user_id, total, date) VALUES (?,?,?)", (2, 150, '2025-10-07'))
cursor.execute("INSERT INTO orders (user_id, total, date) VALUES (?,?,?)", (3, 7, '2025-10-15'))
cursor.execute("INSERT INTO orders (user_id, total, date) VALUES (?,?,?)", (1, 73, '2025-10-05'))
cursor.execute("INSERT INTO orders (user_id, total, date) VALUES (?,?,?)", (2, 30, '2025-10-10'))

cursor.execute("INSERT INTO products (name, price, category) VALUES (?,?,?)", ('Клубника', 15, 'Ягоды'))
cursor.execute("INSERT INTO products (name, price, category) VALUES (?,?,?)", ('Хлеб', 1, 'Продукты'))
cursor.execute("INSERT INTO products (name, price, category) VALUES (?,?,?)", ('Молоко', 2, 'Продукты'))
cursor.execute("INSERT INTO products (name, price, category) VALUES (?,?,?)", ('Iphone', 700, 'Электроника'))
cursor.execute("INSERT INTO products (name, price, category) VALUES (?,?,?)", ('MacBook', 1200, 'Электроника'))
conn.commit()

with open('report.txt', 'w', encoding='utf-8') as file:
    file.write(f"                   | БАЗА ДАННЫХ |                   \n")
    file.write("-" * 53 + "\n")

    file.write(f"Лучший покупатель:\n")
    cursor.execute('''
        SELECT users.name, SUM(orders.total)
        FROM users INNER JOIN orders ON users.id=orders.user_id
        GROUP BY users.name
        ORDER BY SUM(orders.total) DESC
        LIMIT 1
    ''')
    res = cursor.fetchall()
    for r in res:
        file.write(f"Пользователь: {r[0]} | Сумма заказов: {r[1]}$\n")
        file.write("-" * 53 + "\n")

    file.write(f"Количество заказов:\n")
    cursor.execute('''
        SELECT users.name, COUNT(orders.user_id)
        FROM users INNER JOIN orders ON users.id=orders.user_id
        GROUP BY users.name
        ORDER BY COUNT(orders.user_id) DESC
    ''')
    res = cursor.fetchall()
    for r in res:
        file.write(f"Пользователь: {r[0]} | Количество заказов: {r[1]}\n")
    file.write("-" * 53 + "\n")

    file.write(f"Дорогие товары:\n")
    cursor.execute("SELECT name, price FROM products WHERE category = 'Электроника'")
    res = cursor.fetchall()
    for r in res:
        file.write(f"Товар: {r[0]} | Цена: {r[1]}$\n")
    file.write("-" * 53 + "\n")

    file.write(f"ИТОГО:\n")
    cursor.execute('''
        SELECT COUNT(orders.user_id), SUM(orders.total)
        FROM users INNER JOIN orders ON users.id=orders.user_id
    ''')
    res = cursor.fetchall()
    for r in res:
        file.write(f"Всего заказов: {r[0]} | Общая сумма: {r[1]}$\n")

    cursor.execute('''
        SELECT COUNT(orders.user_id), AVG(orders.total)
        FROM users INNER JOIN orders ON users.id=orders.user_id
    ''')
    res = cursor.fetchall()
    for r in res:
        file.write(f"Всего заказов: {r[0]} | Средний чек: {r[1]:.0f}$\n")
        file.write("-" * 53 + "\n")