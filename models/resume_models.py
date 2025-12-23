import pymysql

Connection = pymysql.connect(host="localhost",user="root",password="",port=3306,database="school",cursorclass=pymysql.cursors.DictCursor)
query = Connection.cursor()
create_table = """create table resume(
                    id int primary key auto_increment,
                    name varchar(50),
                    email varchar(50),
                    phone_number int,
                    address  varchar(50),
                    education varchar(50),
                    experience varchar(50),
                    skills text
                    )"""
query.execute(create_table)
Connection.commit()
print("table created successfully")