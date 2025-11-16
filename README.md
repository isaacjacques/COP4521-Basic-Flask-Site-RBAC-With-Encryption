# Module 12: Build an App that uses Encrypt Data in database

---

## Objectives Assessed

- Develop code that encrypts data stored in a database for a  small scale  using third-party Python
libraries discussed in the course.
- Solve a simple programming problem based on various approaches to computer security and
information management.
- Build a small scale real-world application that incorporates the principles of secure computing
including cryptography, network security, and data protection.

---

## Directions

Using Python and the `cryptography`, `Crypto.Cipher`, `Cryptodome.Cipher`, `Cryptodomex.Cipher`, or any
available encryption library ....

---

## 1) Database creation – Encrypt data in the Employee table

This submission requires the following to be submitted in a single Python script.

1. DDL for the table
2. DML for the table- where the following data fields are stored as encrypted data - Name, PhNum,
   and LoginPassword.
3. Use Cursor results from a Select statement to display the information from all the rows in the
   table

### DDL Script Requirements

- You must have a drop table command at the top of your script to drop the table in your database.
- You must have a create table statement
- Your table must contain the following attributes: UserId, Name, Age, PhNum, SecurityLevel, and
LoginPassword
- Your table create script must properly define UserId as the primary key.
- Your script must run to completion without errors.

### DML Script Requirements

- Your script must create at least 6 rows of data in the table created above with relevant data where
the following data fields are stored as encrypted data - Name, PhNum, and LoginPassword

Use Cursor results from a Select statement to display the information from all the rows
in the table

---

## Encrypt data in the EmpPayRaise table

This submission requires the following to be submitted in a single Python script.

1. DDL for the table
2. DML for the table- where the following data fields are stored as encrypted data - RaiseAmt.
3. Use Cursor results from a Select statement to display the information from all the rows in the
   table

### DDL Script Requirements

- You must have a drop table command at the top of your script to drop the table in your database.
- You must have a create table statement
- Your table must contain the following attributes: PayRaiseId, EmpId, PayRaiseDate, RaiseAmt
- Your table create script must properly define PayRaiseId as the primary key.
- The EmpId must match a valid EmpId in the table created in EmployeeCreateDB.py
- Your script must run to completion without errors.

### DML Script Requirements

- Your script must create at least 6 rows of data in the table created above with relevant data where
the following data fields are stored as encrypted data - RaiseAmt
- Note: you may need to convert the number to a string before you encrypt

Use Cursor results from a Select statement to display the information from all the rows
in the table

---

## 2) Frond end App - Encrypt and Decrypt Data coming from database

From the previous project [COP4521-Basic-Flask-Site-RBAC
](https://github.com/isaacjacques/COP4521-Basic-Flask-Site-RBAC)...
Change the following logic to the following pages in your Flask website:

* **Login** - (data values for the following fields Name, PhNum, and LoginPassword should be
  encrypted before they are used to the query the table. However, the Name displayed on the login
  screen should be decrypted.).

* **Add a new Employee** (data values for the following fields Name, PhNum, and LoginPassword
  should be encrypted before they are added to the table).

* **Show my Pay Raises** (data values for the following field RaiseAmt should be decrypted after they
  are pulled from the database table).

* **List Employees** (data values for the following fields Name, PhNum, and LoginPassword should
  be decrypted after they are pulled from the database table).

* **List Pay Raises** (data values for the following field RaiseAmt should be decrypted after they are
  pulled from the database table).

* **Add a Pay Raise** (data values for the following field RaiseAmt should be encrypted before they
  are added to the table).

All other logic must remain the same and work per the directions in Module 10: Basic Flask
Website ([COP4521-Basic-Flask-Site](https://github.com/isaacjacques/COP4521-Basic-Flask-Site)) and Module 11: Basic
Login validation ([COP4521-Basic-Flask-Site-RBAC](https://github.com/isaacjacques/COP4521-Basic-Flask-Site-RBAC))

---

## 3) Decrypted credentials list

You must include a list of decrypted Username, password, and
SecurityLevel for all records in your database so that your mentor can
test your application.

---

## Sample Run

![Sample Run](img/sample_run.jpg)