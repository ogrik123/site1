import mysql.connector
connection = mysql.connector.connect( host='localhost', user='root', password='88228822', database='test_db' )

cursor = connection.cursor(dictionary=True)

# cursor.execute('INSERT into products VALUES(%s,%s,%s,%s)',(5,"курица",3,"птицы",))
# cursor.execute("SELECT * from products")
# cursor.execute('ALTER TABLE post ADD COLUMN author_id')
#
# post = cursor.fetchall()
# print(post)
# cursor.execute('''CREATE TABLE IF NOT EXISTS `like`(
# id INTEGER PRIMARY KEY,
# post_id INTEGER NOT NULL,
# user_id INTEGER NOT NULL
# )''')

connection.commit()
connection.close()