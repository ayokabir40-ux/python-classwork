import pymysql

conn = pymysql.connect(
    host='127.0.0.1',
    user='root',
    passwd='Ayokabir1*&',
    database='classwork',
    port=3306
)

curr = conn.cursor()

# Correct SQL syntax for update
#y = 'UPDATE Python SET id = %s WHERE name = %s'
#values = (2, 'dare'), (3, 'musa'), (4, 'tunde'), (5, 'femi'), (6, 'jt'), (7, 'oni')
#try:
  #  curr.executemany(y, values)

    #conn.commit()
   # print('Records updated successfully!')
#except Exception as e:
 #   print('Error occurred:', e)
  #  conn.rollback()
#finally:
 #   conn.close()

try:
  curr.execute('select * from python')
  output = curr.fetchall()
  for i in output:
   print(i)

except:
 conn.rollback()

conn.close()