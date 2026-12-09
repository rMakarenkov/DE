# Задание 1. Создание Dataframe
# 1) Создайте Spark DataFrame, содержащий информацию о студентах.
# Колонка	Тип	Описание	Null
# id	Integer	Уникальный идентификатор студента	False
# name	String	Имя студента	False
# age	Integer	Возраст студента	False
# course	String	Курс	False
# 2) Добавьте в DataFrame данные как минимум для 5 студентов
# 3) Выведите схему DataFrame
# 4) Выведите первые 3 строки
# В качестве решения задачи необходимо отправить файл с вашим кодом на языке Python.

from pyspark.sql import SparkSession
from pyspark.sql.types import *

spark = SparkSession.builder.appName("CreateDataframe").getOrCreate()

schema = StructType(
    [
        StructField('id', IntegerType(), nullable=False),
        StructField('name', StringType(), nullable=False),
        StructField('age', IntegerType(), nullable=False),
        StructField('course', StringType(), nullable=False)
    ]
)

dicts = [
    {'id': 1, 'name': 'Анна', 'age': 20, 'course': 'Python'},
    {'id': 2, 'name': 'Борис', 'age': 21, 'course': 'Data Science'},
    {'id': 3, 'name': 'Виктор', 'age': 19, 'course': 'Java'},
    {'id': 4, 'name': 'Галина', 'age': 22, 'course': 'SQL'},
    {'id': 5, 'name': 'Дмитрий', 'age': 23, 'course': 'Spark'},
]

df = spark.createDataFrame(dicts, schema=schema)
df.printSchema()
df.show(3)

spark.stop()
