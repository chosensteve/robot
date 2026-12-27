import pymysql as py

q = py.connect(host="localhost", user="root", passwd="1108", database="company")
cur = q.cursor()

id = int(input("ID to search: "))
s = "SELECT * FROM emp WHERE e_id=%s"
cur.execute(s, (id,))
rows = cur.fetchall()
if len(rows) == 0:
    print("Record not found")
else:
    print("Record Found:")

for i in rows:
    print("ID:", i[0])
    print("Name:", i[1])
    print("Departent:", i[2])
    print("Salary:", i[3])

cur.close()
q.close()
