import mysql.connector

def get_connection():

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Amulya@123",
        database="BANK_PDBC"
    )

    return con