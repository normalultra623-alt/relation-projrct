# import psycopg2

# con = psycopg2.connect(
#     dbname="vacancy_db",
#     user="postgres",
#     password="1999",
#     host="localhost",
#     port="5432"
# )

# cur = con.cursor()

# query = """
# CREATE TABLE IF NOT EXISTS jobs (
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


# cur.close()
# con.close()





# import psycopg2

# con = psycopg2.connect(
#     dbname="vacancy_db",
#     user="postgres",
#     password="1999",
#     host="localhost",
#     port="5432"
# )

# cur = con.cursor()

# cur.execute("""
# ALTER TABLE jobs
# DROP COLUMN city;
# """)

# cur.execute("""
# ALTER TABLE jobs
# RENAME COLUMN gain TO salary;
# """)

# cur.execute("""
# ALTER TABLE jobs
# ADD COLUMN company VARCHAR(50);
# """)

# con.commit()


# cur.close()
# con.close()







# import psycopg2

# con = psycopg2.connect(
#     dbname='vacancy_db',
#     user='postgres',
#     password='1999',
#     host='localhost',
#     port='5432'
# )

# cur = con.cursor()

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

# query = """
# INSERT INTO jobs(title, company, salary, expiration_date, lang)
# VALUES (%s, %s, %s, %s, %s)
# """

# for info in info_list:
#     cur.execute(query, info)

# con.commit()


# cur.close()
# con.close()





# cur.execute("""
# SELECT * FROM jobs
# WHERE company='ABB ASC';
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE company='ABB ASC' AND salary < 2000;
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE company='Kontakt Home'
# AND expiration_date < '2022-07-10';
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE lang=False AND salary >= 2500;
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE title LIKE '%proqramçı';
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE title NOT ILIKE '%end%;
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE title ILIKE 'IT%'
# OR title ILIKE 'İT%';
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE lang=True
# ORDER BY salary DESC;
# """)

# cur.execute("""
# SELECT * FROM jobs
# ORDER BY salary DESC
# LIMIT 1;
# """)


# cur.execute("""
# SELECT * FROM jobs
# WHERE expiration_date >= '2022-07-10'
# ORDER BY expiration_date
# OFFSET 1
# LIMIT 4;
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE (title ILIKE '%developer%'
# OR title ILIKE '%proqramçı%')
# AND lang=False;
# """)

# cur.execute("""
# SELECT * FROM jobs
# WHERE company IN
# ('Kontakt Home', 'AzəriMed QSC', 'A2Z Technologies')
# AND salary BETWEEN 2500 AND 3000;
# """)

# cur.execute("""
# SELECT COUNT(*)
# FROM jobs
# WHERE company='ABB ASC'
# AND expiration_date < '2022-07-10';
# """)

# cur.execute("""
# SELECT MAX(salary)
# FROM jobs
# WHERE lang=False;
# """)

# cur.execute("""
# SELECT MIN(salary)
# FROM jobs
# WHERE lang=True;
# """)

# cur.execute("""
# SELECT AVG(salary)
# FROM jobs
# WHERE title ILIKE '%developer%'
# OR title ILIKE '%proqramçı%';
# """)


# cur.execute("""
# SELECT SUM(salary)
# FROM jobs
# WHERE company IN
# ('Kontakt Home', 'AzəriMed QSC', 'A2Z Technologies');
# """)


# import sqlite3

# conn = sqlite3.connect("database.db")
# cursor = conn.cursor()

# cursor.execute(
#     "SELECT * FROM Elanlar WHERE ad LIKE ?",
#     ("%PHP%",)
# )

# netice = cursor.fetchall()

# for elan in netice:
#     print(elan)

# conn.close()



# elanlar = [
#     "Python Developer",
#     "PHP Backend Developer",
#     "Java Developer",
#     "Senior PHP Developer",
#     "C# Programmer"
# ]

# for elan in elanlar:
#     if "PHP" in elan:
#         print(elan)



# elanlar = [
#     {"ad": "Python Developer"},
#     {"ad": "PHP Backend Developer"},
#     {"ad": "Java Developer"},
#     {"ad": "Senior PHP Developer"}
# ]

# for elan in elanlar:
#     if "PHP" in elan["ad"]:
#         print(elan)


# {'ad': 'PHP Backend Developer'}
# {'ad': 'Senior PHP Developer'}



# import sqlite3

# conn=sqlite3.connect("database_db")
# cursor=conn.cursor()


# cursor.execute("""
#                UPDATE elanlar
#                SET maas=maas*1.15
#                WHERE maas<2000
#                  AND bitme_tarixi>='2022-07-10'
#                """)

# conn.commit()
# conn.close()




import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

query = """
SELECT company_name,
AVG(salary) AS average_salary
FROM vacancies
WHERE expire_date >= CURRENT_DATE
GROUP BY company_name
HAVING AVG(salary) > 2000;
"""

cursor.execute(query)

for row in cursor.fetchall():
    print(f"Şirkət: {row[0]}, Orta maaş: {row[1]:.2f}")

conn.close()



