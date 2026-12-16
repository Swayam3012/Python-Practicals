
import sqlite3

con = sqlite3.connect("Student22.db")

cur = con.cursor()

cur.execute("CREATE TABLE Student22(Name, Roll_No, Marks)")

cur.execute("""
    INSERT INTO Student22 VALUES
    ('SUMIT', 79, 90),
    ('ARYAN', 125, 85)
""")

con.commit()

res = cur.execute("SELECT * FROM Student22")

print(res.fetchall())

data = [
    ("PRATIK", 100, 88),
    ("SAIRAJ", 82, 97)
]

cur.executemany("INSERT INTO Student22 VALUES(?, ?, ?)", data)

con.commit()

for row in cur.execute("SELECT * FROM Student22 ORDER BY Name"):
    print(row)

con.close()

new_con = sqlite3.connect("Student22.db")
new_cur = new_con.cursor()

res = new_cur.execute("SELECT Name, Marks FROM Student22 ORDER BY Marks DESC")

print("Student with highest marks:", res.fetchone())

new_con.close()

