import psycopg2


def create_connection():

    try:
     conn = psycopg2.connect(
        database= "purchase_data",
        user="postgres",
        password="amit12",
        host="localhost",
        port=5432
        )
     return conn
    except Exception as e:
        print('Error occured',e)
