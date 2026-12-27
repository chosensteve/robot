import pymysql as py

q = py.connect(host="localhost", user="root", passwd="1108", database="company")
cur = q.cursor()

e_id = int(input("ID to update: "))
e_sal = int(input("new salary: "))

s = "UPDATE emp SET e_sal=%s WHERE e_id=%s"
cur.execute(s, (e_sal, e_id))
q.commit()

print("Record updated")

cur.execute("SELECT * FROM emp")
rows = cur.fetchall()
for i in rows:
    print("ID:", i[0])
    print("Name:", i[1])
    print("Department:", i[2])
    print("Salary:", i[3])
    print()

cur.close()
q.close()
