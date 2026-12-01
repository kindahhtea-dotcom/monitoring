import psycopg2
import sys

try:
	#trying to connect to test_db database
	conn = psycopg2.connect(
		host="127.0.0.1",
		database="test_db",
		user="test_user",
		password="12345"
	)

	#if connected creates a cursor 
	cur = conn.cursor()
	cur.execute("SELECT 1;")
	result = cur.fetchone()

	#cut connection
	cur.close()
	conn.close()

	print("Success: Database is avalible and responds!")
	sys.exit(0) #success 

except Exception as e:
	#in case of an error (wrong password, db won't respond etc...)
	print(f"ERROR: Couldn't connect to database. Error: {e}")
	sys.exit(1) #error
