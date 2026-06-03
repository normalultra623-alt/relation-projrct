# import psycopg2

# conn=psycopg2.connect('dbname=product_db  user=postgres  host=localhost  port=5432  password=1999')
# cur=conn.cursor()


# query="""CREATE DATABASE product(
# id SERIAL PRIMARY KEY,
# title VARCHAR(50)
# description TEXT,
# view_count INT default 0,
# gener_id INT,
# release DATE,
# has_fragmen BOOLEAN
# );
# """

# cur.execute(query)
# conn.commit()


# data={
#     "id": 1,
#     "title":"eBay",
#     "description":"A Online Work",
#     "view_count": 1118,
#     "gener_id": 4,
#     "release": "1995-9-3",
#     "has_fragman": True
# },
# {
#     "id": 2,
#     "title":"Boy club",
#     "description":"Boy worker required",
#     "view_count": 993,
#     "gener_id": 1,
#     "release": "1996-9-19",
#     "has_fragman": True   
# },
# {
#     "id": 3,
#     "title":"sportmaster",
#     "description":"Sport online short from russia",
#     "view_count": 1005,
#     "gener_id": 3,
#     "release": "1992-10-10",
#     "has_fragman": True   
# },
# {
#     "id": 4,
#     "title":"Starbucks",
#     "description":"Coffee Shop",
#     "view_count": 11000,
#     "gener_id": 2,
#     "release": "1994-2-19",
#     "has_fragman": True   
# },
# {
#     "id": 5,
#     "title":"KFC",
#     "description":"Restuarants network",
#     "view_count": 7800,
#     "gener_id": 6,
#     "release": "1980-9-9",
#     "has_fragman": True   
# },
# {
#     "id": 6,
#     "title":"adidasshop",
#     "description":"a sport stuffs from sport shop",
#     "view_count": 5000,
#     "gener_id": 5,
#     "release": "1970-7-4",
#     "has_fragman": True   
# },
# {
#     "id": 7,
#     "title":"Channel",
#     "description":"Parfummery from Paris",
#     "view_count": 4390,
#     "gener_id": 9,
#     "release": "1968-3-15",
#     "has_fragman": True   
# },
# {
#     "id": 1,
#     "title":"ebay",
#     "description":"A Online Work",
#     "view_count": 1118,
#     "gener_id": 4,
#     "release": "1995-9-3",
#     "has_fragman": True   
# },
# {
#     "id": 1,
#     "title":"eBay",
#     "description":"A Online Work",
#     "view_count": 1118,
#     "gener_id": 4,
#     "release": "1995-9-3",
#     "has_fragman": True   
# }



# query="""
# INSERT INTO movie(title,description,view_count,gener_id,release,has_fragman)
# VLAUES(%s,%s,%s,%s,%s,%s);
# """


# for info in data:
#     cursor.execute(query, (['title'][:5],info['description'][:8],info['view_count'],info['gener_id'],info['release'],info['has_fragman']))


# query='SELECT * FROM product;'
# cur.execute(query)
# print(cur.fetchall())



# import psycopg2

# conn = psycopg2.connect("jobs.db")
# cursor = conn.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS jobs (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     title TEXT NOT NULL,
#     gain REAL NOT NULL,
#     expiration_date TEXT NOT NULL,
#     lang TEXT,
#     city TEXT NOT NULL
# )
# """)

# conn.commit()

# print("jobs cədvəli uğurla yaradıldı.")

# conn.close()






# import psycopg2

# conn = psycopg2.connect("jobs.db")
# cursor = conn.cursor()

# cursor.execute("ALTER TABLE jobs RENAME COLUMN gain TO salary")

# cursor.execute("ALTER TABLE jobs ADD COLUMN company TEXT")

# conn.commit()
# conn.close()



# import psycopg2


# con=psycopg2.connect('dbname=vacancy_db user=postgres host=localhost port=5432 password=1999')
# cur=con.cursor()

# def show(cursor):
#     length=20
#     print(*[desc[0].ljust(20) for desc in cursor.description])
#     print('-'*140)
#     result=cur.fetchall()
#     for row in result:
#         for col in row:
#             print(str(col).ljust(length)[:17], end='')
#         print()


# query="""
# CREATE TABLE jobs(
#     id SERIAL PRIMARY KEY,
#     title TEXT,
#     gain INT,
#     expiration_date DATE,
#     lang BOOLEAN,
#     city VARCHAR(50)
# );


# """


# cur.execute(query)
# con.commit()

# query="""
# ALTER TABLE jobs DROP COLUMN city;
# ALTER TABLE jobs RENAME gain to salary;
# ALTER TABLE jobs ADD COLUMN company VARCHAR(40)

# """
# info_list = [
#     ('iOS developer', 'A2Z Technologies', 3500, '2022-07-18', True),
#     ('Tender üzrə mütəxəssis', 'A2Z Technologies', 1500, '2022-06-11', False),
#     ('Məlumat bazası üzrə inzibatçı', 'ABB ASC', 1500, '2022-07-12', True),
#     ('Database Administrator', 'A2Z Technologies', 2500, '2022-07-14', True),
#     ('Front-End Developer', 'AzəriMed QSC', 1500, '2022-07-23', False),
#     ('Proqram təminatının testləşdirilməsi üzrə mühəndis',
#      'ABB ASC', 1500, '2022-08-10', False),
#     ('Back-end üzrə proqramçı', 'ABB ASC', 4100, '2022-07-11', True),
#     ('Biznes analitika üzrə Baş mütəxəssis ', 'ABB ASC', 2200, '2022-07-03', True),
#     ('Android proqramçı', 'ABB ASC', 1300, '2022-07-22', True),
#     ('Front-end üzrə proqramçı', 'ABB ASC', 3200, '2022-07-06', True),
#     ('Full stack PHP proqramçı', 'AzəriMed QSC', 2400, '2022-07-17', False),
#     ('Avtomatlaşdırılmış əməliyyat sistemi üzrə proqramçı',
#      'ABB ASC', 2700, '2022-07-15', True),
#     ('Proqram təminatı üzrə mühəndis', 'Kontakt Home', 2700, '2022-07-13', False),
#     ('Hüquqşünas', 'Kontakt Home', 1500, '2022-07-03', False),
#     ('Çatdırılma xidmətləri üzrə fəhlə', 'Kontakt Home', 500, '2022-07-15', True),
#     ('PHP developer', 'ARIS', 1500, '2022-07-11', True),
#     ('Məhsul üzrə menecer', 'Kontakt Home', 2800, '2022-07-05', True),
#     ('Proqram təminatı üzrə aparıcı mühəndis',
#      'Kontakt Home', 2500, '2022-07-02', False),
#     ('İT sənədləşməsi üzrə mütəxəssis', 'Azericard', 1500, '2022-07-25', True),
#     ('Information Security Specialist', 'DEFSCOPE LLC', 2500, '2022-07-03', False),
#     ('IT Helpdesk', 'Azericard', 1500, '2022-07-30', True),
#     ('Cybersecurity Business Development Internship',
#      'DEFSCOPE LLC', 2900, '2022-07-19', False),
#     ('Vue.js developer', 'ARIS', 1500, '2022-07-29', True),
# ]
# query='''
# INSERT INTO jobs(title, company, salary, expiration_date, lang)VALUES(%s, %s, %s, %s, %s)


# '''
# for i in info_list:
#     cur.execute(query,i)
# cur.execute(query)
# con.commit()

# cur.execute(query)
# show(cur)








