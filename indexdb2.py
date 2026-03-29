import pymysql
user_id = int(input('Enter your id: '))
user_name = input('Enter your name: ')
user_country = input('Enter your country: ')

conn = pymysql.connect(
    host='127.0.0.1',
    user='root',
    passwd='Ayokabir1*&',
    database='classwork',
    port=3306
)

curr = conn.cursor()

y = ('INSERT INTO Python(Id, Name, Country) VALUES(%s, %s, %s)')
values = (user_id, user_name, user_country)
try:
    curr.execute(y, values)

    conn.commit()
    print("Data inserted successfully!")

except Exception as e:
    print("Error occurred:", e)
    conn.rollback()
finally:
  conn.close()