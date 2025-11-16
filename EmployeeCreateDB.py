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
AES_KEY = b"16ByteFixedKey!!"# must match EmployeePayRaiseHistoryCreateDB.py

def enc(s: str) -> bytes:
    return AES.new(AES_KEY, AES.MODE_ECB).encrypt(pad(s.encode(), 16))

def main():
    con = sqlite3.connect(DB)
    cur = con.cursor()

    cur.execute("DROP TABLE IF EXISTS employees")
    print("Employee table dropped.")
    cur.execute("""
        CREATE TABLE employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name BLOB NOT NULL,
            age INTEGER NOT NULL,
            phone BLOB NOT NULL,
            security_level INTEGER NOT NULL CHECK (security_level BETWEEN 1 AND 3),
            login_password BLOB NOT NULL
        )
    """)
    print("Employee Table created.")

    rows = [
        ("PDiana",   34, "123-675-7645", 1, "test123"),
        ("TJones",   68, "895-345-6523", 2, "test123"),
        ("AMath",    29, "428-197-3967", 3, "test123"),
        ("BSmith",   37, "239-567-3498", 2, "test123"),
        ("JDoe",     33, "321-111-2222", 1, "test123"),
        ("IJacques",  26, "321-777-8888", 2, "test123"),
    ]
    enc_rows = [(enc(n), a, enc(p), s, enc(w)) for (n,a,p,s,w) in rows]
    cur.executemany(
        "INSERT INTO employees(name,age,phone,security_level,login_password) VALUES (?,?,?,?,?)",
        enc_rows
    )
    con.commit()

    for r in cur.execute("SELECT id, name, age, phone, security_level, login_password FROM employees"):
        print(r)

    con.close()
    print("Connection closed.")

if __name__ == "__main__":
    main()