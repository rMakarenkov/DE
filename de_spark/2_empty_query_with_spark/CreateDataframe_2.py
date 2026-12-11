# Задание 2. Создание сложного Dataframe
# 1) Создайте Spark DataFrame, представляющий заказы в интернет-магазине.
# Колонка	Тип	Описание	Null
# order_id	Integer	Уникальный идентификатор заказа	False
# customer_name	String	Имя покупателя	False
# order_date	Date	Дата заказа	False
# items	Struct	Вложенная структура:	False
#           product_name	String	Название продукта	False
#           quantity	Integer	Количество	False
#           price	Double	Цена за единицу	False
# 2) Добавьте в DataFrame данные как минимум для 3 заказов
# 3) Выведите схему DataFrame
# 4) Выведите первые 2 строки
# В качестве решения задачи необходимо отправить файл с вашим кодом на языке Python.

from datetime import date

from pyspark.sql import SparkSession
from pyspark.sql.types import *

spark = SparkSession.builder.appName("CreateDataframe").getOrCreate()

schema = StructType(
    [
        StructField('order_id', IntegerType(), nullable=False),
        StructField('customer_name', StringType(), nullable=False),
        StructField('order_date', DateType(), nullable=False),
        StructField('items', StructType([
            StructField('product_name', StringType(), nullable=False),
            StructField('quantity', IntegerType(), nullable=False),
            StructField('price', DoubleType(), nullable=False),
        ]), nullable=False)
    ]
)

dicts = [
    {
        'order_id': 1,
        'customer_name': 'Анна',
        'order_date': date(2026, 12, 1),
        'items': {'product_name': 'Ноутбук', 'quantity': 1, 'price': 75000.0},
    },
    {
        'order_id': 2,
        'customer_name': 'Борис',
        'order_date': date(2026, 12, 3),
        'items': {'product_name': 'Мышь', 'quantity': 2, 'price': 1500.0},
    },
    {
        'order_id': 3,
        'customer_name': 'Виктор',
        'order_date': date(2026, 12, 5),
        'items': {'product_name': 'Клавиатура', 'quantity': 1, 'price': 4200.0},
    },
]

df = spark.createDataFrame(dicts, schema=schema)
df.printSchema()
df.show(2, truncate=False)

spark.stop()
