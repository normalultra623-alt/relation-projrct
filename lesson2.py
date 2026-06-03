# import psycopg2

# conn = psycopg2.connect(
#     dbname="movie_db",
#     user="postgres",
#     host="localhost",
#     port="5432",
#     password="1999"
# )

# cur = conn.cursor()

# query = """
# CREATE TABLE IF NOT EXISTS movie (
#     id SERIAL PRIMARY KEY,
#     title VARCHAR(50) NOT NULL,
#     description TEXT,
#     view_count INT DEFAULT 0,
#     genre_id INT,
#     release_date DATE,
#     has_fragman BOOLEAN
# );
# """

# cur.execute(query)

# conn.commit()

# print("Table yaradıldı!")

# data = [
#     {
#         "title": "The Avengers",
#         "description": "Earth's mightiest heroes must come together"
#     }
# ]

# insert_query = """
# INSERT INTO movie (title, description)
# VALUES (%s, %s);
# """

# for item in data:
#     cur.execute(insert_query, (item["title"], item["description"]))

# conn.commit()

# print("Məlumat əlavə olundu!")

# cur.close()
# conn.close()








# import psycopg2

# conn = psycopg2.connect(
#     dbname="postgres",
#     user="postgres",
#     password="1999",
#     host="localhost",
#     port="5432"
# )

# conn.autocommit = True
# cur = conn.cursor()

# cur.execute("CREATE DATABASE store")

# cur.close()
# conn.close()

# conn = psycopg2.connect(
#     dbname="store",
#     user="postgres",
#     password="1999",
#     host="localhost",
#     port="5432"
# )

# cur = conn.cursor()

# cur.execute("""
# CREATE TABLE IF NOT EXISTS sellers (
#     id SERIAL PRIMARY KEY,
#     seller_name VARCHAR(50) NOT NULL
# )
# """)

# cur.execute("""
# CREATE TABLE IF NOT EXISTS product (
#     id SERIAL PRIMARY KEY, -- öz-özünə artan, unikal

#     product_name VARCHAR(50) NOT NULL, -- max 50 hərf

#     stock_count INT DEFAULT 0, -- stok sayı

#     discount BOOLEAN NOT NULL, -- endirim var/yox

#     seller_id INT, -- seller əlaqəsi

#     created_date DATE, -- yerləşdirilmə tarixi

#     created_time TIME, -- yerləşdirilmə saatı

#     expire_date DATE, -- son istifadə tarixi

#     price NUMERIC(10,2) NOT NULL, -- qiymət

#     sales_count INT DEFAULT 0, -- satış sayı

#     barcode VARCHAR(100) UNIQUE NOT NULL, -- unikal barcode

#     FOREIGN KEY (seller_id)
#     REFERENCES sellers(id)
# )
# """)

# conn.commit()

# print("Database və table-lər uğurla yaradıldı!")

# cur.close()
# conn.close()


