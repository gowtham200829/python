show databases;
create database school;
use school;
create table stu(sid int not null auto_increment primary key,sname varchar(250),sage varchar(250),sbacth varchar(250),phoneno varchar(250));
insert into stu(sname,sage,sbacth,phoneno) values('tahmeem','17','2024-25','9182736464');
select * from stu;
update stu set sname='afsal',phoneno='832194830750' where sid='2';
delete from stu where sid='4';








mport pymysql

# Connect to the database
connection = pymysql.connect(
    host='localhost',
    user='root',
    password='livewire',
)


try:
    with connection.cursor() as cursor:
        """ cursor.execute("create database Thameem") """
        cursor.execute("use thameem") 

        # 1. Create table if not exists
        create_table = """        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100)
        )
        """
        cursor.execute(create_table)
        connection.commit()

        # 2. Insert data
        insert_query = "INSERT INTO users (name, email) VALUES (%s, %s)"
        cursor.execute(insert_query, ('thameem ', 'thameem@example.com'))
        connection.commit()

        # 3. Read data
        cursor.execute("SELECT * FROM users")
        result = cursor.fetchall()
        print("All users:")
        for row in result:
            print(row)

        # 4. Update data
        update_query = "UPDATE users SET name = %s WHERE id = %s"
        cursor.execute(update_query, ('afsal', 2))
        connection.commit()

        cursor.execute("SELECT * FROM users")
        result = cursor.fetchall()
        print("All users:")
        for row in result:
            print(row)

        
        # 5. Delete data
        delete_query = "DELETE FROM users WHERE id = %s"
        cursor.execute(delete_query, (1))
        connection.commit()


finally:
    connection.close()
