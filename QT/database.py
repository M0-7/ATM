import sqlite3

conn = sqlite3.connect('accounts.db')  # Creates a new database file if it doesn’t exist
cursor = conn.cursor()

def parse():
    with open("./sql/init.sql") as f:
        creation = f.read().split("\n")
    with open("./sql/add.sql") as f:
        insertion = f.read().split("\n")
    return creation, insertion 

def create_table():
    creation,insertion = parse()
    for _ in creation:
        cursor.execute(_)  
    conn.commit()

    try:
        for _ in insertion:
            cursor.execute(_)
            conn.commit()
    except sqlite3.IntegrityError:
        pass

def check_login(username, password):
    query = 'SELECT username, password FROM Accounts WHERE username = ? AND password = ?'
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    if result == None:
        return False
    else:
        return True