import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="clinic_db"
)

cursor = db.cursor()

cursor.execute("""
SELECT a.title,
       d.first_name,
       d.last_name,
       c.category_name
FROM Article a
JOIN Doctor d ON a.doctor_id = d.doctor_id
JOIN Category c ON a.category_id = c.category_id
""")

for row in cursor.fetchall():
    print(row)

db.close()









from sqlalchemy import Column, Integer, String, Text, ForeignKey, create_engine
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Department(Base):
    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True)
    department_name = Column(String(100), nullable=False)

    doctors = relationship("Doctor", back_populates="department")


class Doctor(Base):
    __tablename__ = "doctors"

    doctor_id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    specialty = Column(String(100))

    department_id = Column(Integer,
                           ForeignKey("departments.department_id"))

    department = relationship("Department",
                              back_populates="doctors")

    articles = relationship("Article",
                            back_populates="doctor")


class Category(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True)
    category_name = Column(String(100), nullable=False)

    articles = relationship("Article",
                            back_populates="category")


class Article(Base):
    __tablename__ = "articles"

    article_id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    content = Column(Text)

    doctor_id = Column(Integer,
                       ForeignKey("doctors.doctor_id"))

    category_id = Column(Integer,
                         ForeignKey("categories.category_id"))

    doctor = relationship("Doctor",
                          back_populates="articles")

    category = relationship("Category",
                            back_populates="articles")


engine = create_engine("sqlite:///clinic.db")

Base.metadata.create_all(engine)
