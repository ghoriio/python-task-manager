import sqlite3

conn = sqlite3.connect(':memory:')
cursor = conn.cursor()
cursor.execute('CREATE TABLE users (name TEXT, role TEXT)')
cursor.execute("INSERT INTO users VALUES ('admin', 'superuser')")
cursor.execute("INSERT INTO users VALUES ('user1', 'guest')")
conn.commit()

print("НЕБЕЗОПАСНЫЙ ВАРИАНТ")
username = "' OR '1'='1" 
query = "SELECT name FROM users WHERE name = '" + username + "'"
print(f"Запрос: {query}")
try:
    cursor.execute(query)
    print("Результат:", cursor.fetchall()) 
except Exception as e:
    print("Ошибка:", e)

print("\nБЕЗОПАСНЫЙ ВАРИАНТ")
username = "' OR '1'='1"
query = "SELECT name FROM users WHERE name = ?"
print(f"Запрос: {query}, параметры: ({username},)")
cursor.execute(query, (username,))
print("Результат:", cursor.fetchall())