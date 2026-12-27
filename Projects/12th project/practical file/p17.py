import pymysql as py
q = py.connect(host="localhost", user="root", passwd="1108", database="company")
cur = q.cursor()

while True:
    e_id = int(input("ID: "))
    e_name = input("Name: ")
    e_dept = input("Department: ")
    e_sal = int(input("Salary: "))
    s = "INSERT INTO emp VALUES(%s, %s, %s,%s)"
    cur.execute(s, (e_id, e_name, e_dept, e_sal))
    q.commit()
    print("Record inserted")
    c = input("Add more (y/n): ").lower()
    if c == 'n':
        break

cur.execute("SELECT * FROM emp")
rows = cur.fetchall()
print("All records:")
for r in rows:
    print(r)

cur.close()
q.close()
