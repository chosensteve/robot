import pymysql as py

q = py.connect(host="localhost", user="root", passwd="dps123")
cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS school_db")
cur.execute("USE school_db")
cur.execute("""
CREATE TABLE IF NOT EXISTS employ(
 e_id INT PRIMARY KEY,
 e_name VARCHAR(30),
 e_dept VARCHAR(20),
 e_sal INT
)
""")
print("Database and table created successfully")

cur.close()
q.close()
