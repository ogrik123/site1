import mysql.connector
from werkzeug.security import generate_password_hash

connection = mysql.connector.connect( host='localhost', user='root', password='88228822', database='test_db' )

cursor = connection.cursor()

# cursor.execute('''CREATE TABLE `user_profile`
# (id INTEGER PRIMARY KEY AUTO_INCREMENT,
# username VARCHAR(255) UNIQUE NOT NULL,
# password_hash VARCHAR(255) NOT NULL);
# ''')
# cursor.execute("SELECT * from post")
# cursor.execute('ALTER TABLE post ADD user_profile INTEGER')
# cursor.execute('INSERT INTO user_profile VALUES(%s,%s,%s)',
#                (2,'poop',generate_password_hash('popka', method="pbkdf2:sha256")))
# cursor.execute('UPDATE post SET user_profile = 1')


connection.commit()
cursor.close()
