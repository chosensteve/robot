import pymysql as py

q = py.connect(host="localhost", user="root", passwd="1108")
cur = q.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS company")
cur.execute("USE company")
cur.execute("""
CREATE TABLE IF NOT EXISTS emp(
 e_id INT PRIMARY KEY,
 e_name VARCHAR(30),
 e_dept VARCHAR(20),
 e_sal INT
)
""")
print("Database and table created successfully")

cur.close()
q.close()
