# import sqlite3

# connection=sqlite3.connect('company.db')

# cursor=connection.cursor()

# table_info_1='''CREATE TABLE EMPLOYEES(ID (INTEGER,PRIMARY KEY),
# NAME VARCHAR(25),DEPARTMENT VARCHAR(25), SALARY INT)'''

# table_info_2='''CREATE TABLE SALES(SALE_ID (INTEGER,PRIMARY KEY),
# EMPLOYEE_ID(INT), AMOUNT(INT),SALE_DATE(VARCHAR(25))'''

# cursor.execute(table_info_1)
# cursor.execute(table_info_2)


# # EMPLOYEES 
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(1,'Rahul','IT',55000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(2,'Priya','HR',40000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(3,'Amit','Sales',45000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(4,'Neha','Finance',60000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(5,'Rohit','IT',65000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(6,'Sneha','Marketing',42000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(7,'Vikash','Sales',48000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(8,'Anjali','HR',39000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(9,'Karan','IT',70000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(10,'Pooja','Finance',58000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(11,'Arjun','Marketing',46000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(12,'Simran','Sales',52000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(13,'Deepak','IT',62000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(14,'Riya','HR',41000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(15,'Manish','Finance',75000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(16,'Kavita','Marketing',44000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(17,'Saurabh','Sales',49000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(18,'Meena','IT',68000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(19,'Aditya','Finance',63000)''')
# cursor.execute('''INSERT INTO EMPLOYEES VALUES(20,'Shreya','Marketing',50000)''')

# #SALES
# cursor.execute('''INSERT INTO SALES VALUES(101,1,15000,'2026-01-05')''')
# cursor.execute('''INSERT INTO SALES VALUES(102,3,22000,'2026-01-06')''')
# cursor.execute('''INSERT INTO SALES VALUES(103,7,18000,'2026-01-07')''')
# cursor.execute('''INSERT INTO SALES VALUES(104,5,30000,'2026-01-08')''')
# cursor.execute('''INSERT INTO SALES VALUES(105,12,25000,'2026-01-09')''')
# cursor.execute('''INSERT INTO SALES VALUES(106,2,12000,'2026-01-10')''')
# cursor.execute('''INSERT INTO SALES VALUES(107,9,35000,'2026-01-11')''')
# cursor.execute('''INSERT INTO SALES VALUES(108,17,20000,'2026-01-12')''')
# cursor.execute('''INSERT INTO SALES VALUES(109,4,28000,'2026-01-13')''')
# cursor.execute('''INSERT INTO SALES VALUES(110,6,16000,'2026-01-14')''')
# cursor.execute('''INSERT INTO SALES VALUES(111,1,19000,'2026-01-15')''')
# cursor.execute('''INSERT INTO SALES VALUES(112,3,24000,'2026-01-16')''')
# cursor.execute('''INSERT INTO SALES VALUES(113,13,32000,'2026-01-17')''')
# cursor.execute('''INSERT INTO SALES VALUES(114,15,40000,'2026-01-18')''')
# cursor.execute('''INSERT INTO SALES VALUES(115,7,21000,'2026-01-19')''')
# cursor.execute('''INSERT INTO SALES VALUES(116,20,27000,'2026-01-20')''')
# cursor.execute('''INSERT INTO SALES VALUES(117,10,23000,'2026-01-21')''')
# cursor.execute('''INSERT INTO SALES VALUES(118,18,38000,'2026-01-22')''')
# cursor.execute('''INSERT INTO SALES VALUES(119,12,29000,'2026-01-23')''')
# cursor.execute('''INSERT INTO SALES VALUES(120,19,33000,'2026-01-24')''')



# print("The inserted Records are:")

# data=cursor.execute('''SELECT * FROM EMPLOYEES''')
# data_1=cursor.execute('''SELECT * FROM SALES''')


# for row in data:
#     print(row)

# for row in data_1:
#     print(row)

# connection.commit()  

# connection.close()



import sqlite3

# Connect to SQLite database
connection = sqlite3.connect('company.db')

# Create cursor
cursor = connection.cursor()

# --------------------------------
# CREATE EMPLOYEES TABLE
# --------------------------------

table_info_1 = '''
CREATE TABLE IF NOT EXISTS EMPLOYEES (
    ID INTEGER PRIMARY KEY,
    NAME VARCHAR(25),
    DEPARTMENT VARCHAR(25),
    SALARY INT
)
'''

# --------------------------------
# CREATE SALES TABLE
# --------------------------------

table_info_2 = '''
CREATE TABLE IF NOT EXISTS SALES (
    SALE_ID INTEGER PRIMARY KEY,
    EMPLOYEE_ID INT,
    AMOUNT INT,
    SALE_DATE VARCHAR(25),
    FOREIGN KEY (EMPLOYEE_ID) REFERENCES EMPLOYEES(ID)
)
'''

cursor.execute(table_info_1)
cursor.execute(table_info_2)

# --------------------------------
# INSERT EMPLOYEES RECORDS
# --------------------------------

cursor.execute('''INSERT INTO EMPLOYEES VALUES(1,'Rahul','IT',55000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(2,'Priya','HR',40000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(3,'Amit','Sales',45000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(4,'Neha','Finance',60000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(5,'Rohit','IT',65000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(6,'Sneha','Marketing',42000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(7,'Vikash','Sales',48000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(8,'Anjali','HR',39000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(9,'Karan','IT',70000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(10,'Pooja','Finance',58000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(11,'Arjun','Marketing',46000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(12,'Simran','Sales',52000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(13,'Deepak','IT',62000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(14,'Riya','HR',41000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(15,'Manish','Finance',75000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(16,'Kavita','Marketing',44000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(17,'Saurabh','Sales',49000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(18,'Meena','IT',68000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(19,'Aditya','Finance',63000)''')
cursor.execute('''INSERT INTO EMPLOYEES VALUES(20,'Shreya','Marketing',50000)''')

# --------------------------------
# INSERT SALES RECORDS
# --------------------------------

cursor.execute('''INSERT INTO SALES VALUES(101,1,15000,'2026-01-05')''')
cursor.execute('''INSERT INTO SALES VALUES(102,3,22000,'2026-01-06')''')
cursor.execute('''INSERT INTO SALES VALUES(103,7,18000,'2026-01-07')''')
cursor.execute('''INSERT INTO SALES VALUES(104,5,30000,'2026-01-08')''')
cursor.execute('''INSERT INTO SALES VALUES(105,12,25000,'2026-01-09')''')
cursor.execute('''INSERT INTO SALES VALUES(106,2,12000,'2026-01-10')''')
cursor.execute('''INSERT INTO SALES VALUES(107,9,35000,'2026-01-11')''')
cursor.execute('''INSERT INTO SALES VALUES(108,17,20000,'2026-01-12')''')
cursor.execute('''INSERT INTO SALES VALUES(109,4,28000,'2026-01-13')''')
cursor.execute('''INSERT INTO SALES VALUES(110,6,16000,'2026-01-14')''')
cursor.execute('''INSERT INTO SALES VALUES(111,1,19000,'2026-01-15')''')
cursor.execute('''INSERT INTO SALES VALUES(112,3,24000,'2026-01-16')''')
cursor.execute('''INSERT INTO SALES VALUES(113,13,32000,'2026-01-17')''')
cursor.execute('''INSERT INTO SALES VALUES(114,15,40000,'2026-01-18')''')
cursor.execute('''INSERT INTO SALES VALUES(115,7,21000,'2026-01-19')''')
cursor.execute('''INSERT INTO SALES VALUES(116,20,27000,'2026-01-20')''')
cursor.execute('''INSERT INTO SALES VALUES(117,10,23000,'2026-01-21')''')
cursor.execute('''INSERT INTO SALES VALUES(118,18,38000,'2026-01-22')''')
cursor.execute('''INSERT INTO SALES VALUES(119,12,29000,'2026-01-23')''')
cursor.execute('''INSERT INTO SALES VALUES(120,19,33000,'2026-01-24')''')

# --------------------------------
# COMMIT CHANGES
# --------------------------------

connection.commit()

# --------------------------------
# DISPLAY EMPLOYEES RECORDS
# --------------------------------

print("\nThe EMPLOYEES Records are:")

data = cursor.execute('''SELECT * FROM EMPLOYEES''')

for row in data:
    print(row)

# --------------------------------
# DISPLAY SALES RECORDS
# --------------------------------

print("\nThe SALES Records are:")

data_1 = cursor.execute('''SELECT * FROM SALES''')

for row in data_1:
    print(row)

# --------------------------------
# CLOSE CONNECTION
# --------------------------------

connection.close()

print("\nDatabase created and records inserted successfully!")
