



import psycopg2

dsn = "dbname=bike_rent user=bike_user password=postgres host=localhost port=5432"
print(repr(dsn))  # покажет если есть мусор

for i, ch in enumerate(dsn):
    print(i, ch, repr(ch))


conn = psycopg2.connect(dsn)
print("✅ Подключение успешно!")
conn.close()
