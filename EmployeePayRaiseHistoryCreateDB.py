"""
Name: Isaac Jacques
Date: 11-16-25
Assignment: Module12 Flask App with Encrypt Data in database
Due Date:11-16-25
About this project:
Assumptions: NA
All work below was performed by Isaac Jacques """
import sqlite3
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

DB = "employees.db"
AES_KEY = b"16ByteFixedKey!!"# must match EmployeeCreateDB.py

def enc_amt(x: float) -> bytes:
    s = f"{x:.2f}"
    return AES.new(AES_KEY, AES.MODE_ECB).encrypt(pad(s.encode(), 16))

def main():
    con = sqlite3.connect(DB)
    cur = con.cursor()

    cur.execute("DROP TABLE IF EXISTS emp_pay_raises")
    print("EmpPayRaise table dropped.")
    cur.execute("""
        CREATE TABLE emp_pay_raises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            emp_id INTEGER NOT NULL,
            pay_raise_date TEXT NOT NULL,
            raise_amt BLOB NOT NULL,
            FOREIGN KEY (emp_id) REFERENCES employees(id) ON DELETE CASCADE
        )
    """)
    print("EmpPayRaise Table created.")

    rows = [
        (1, "2020-01-11", 213.77),
        (2, "2022-04-17",  37.33),
        (3, "2024-09-21", 1324.98),
        (1, "2025-01-31",  67.99),
        (5, "2024-10-10", 100.00),
        (6, "2024-11-12",  55.55),
    ]
    enc_rows = [(e, d, enc_amt(a)) for (e, d, a) in rows]
    cur.executemany(
        "INSERT INTO emp_pay_raises(emp_id, pay_raise_date, raise_amt) VALUES (?,?,?)",
        enc_rows
    )
    con.commit()

    for r in cur.execute("SELECT id, emp_id, pay_raise_date, raise_amt FROM emp_pay_raises"):
        print(r)

    con.close()
    print("Connection closed.")

if __name__ == "__main__":
    main()