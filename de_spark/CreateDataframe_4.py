# Задачи:
# 1) Отсортируйте заказы по дате заказа в порядке убывания (самые новые заказы первые), сохраните в df_sorted_by_date и напечатайте содержимое.
# 2) Отсортируйте заказы по цене товара в порядке возрастания, сохраните в df_sorted_by_price и напечатайте содержимое.
# 3) Отсортируйте заказы сначала по имени клиента (по алфавиту), а затем по количеству товаров (по убыванию), сохраните в df_sorted_by_name_quantity и напечатайте содержимое.
# 4) Отсортируйте заказы по общей стоимости заказа (цена * количество) в порядке убывания, сохраните в df_sorted_by_total_cost и напечатайте содержимое.
# 5) Отсортируйте заказы по названию продукта в алфавитном порядке, а затем по дате заказа в порядке убывания, сохраните в df_sorted_by_product_date и напечатайте содержимое.


from datetime import datetime

from pyspark.sql import SparkSession
from pyspark.sql.types import (
    StructType,
    StructField,
    IntegerType,
    StringType,
    DateType,
    DoubleType,
)
from pyspark.sql.functions import *


# Создаем SparkSession
spark = SparkSession.builder.appName("DataFrameFilteringPractice").getOrCreate()

schema = StructType(
    [
        StructField("order_id", IntegerType(), False),
        StructField("customer_name", StringType(), False),
        StructField("order_date", DateType(), False),
        StructField(
            "items",
            StructType(
                [
                    StructField("product_name", StringType(), False),
                    StructField("quantity", IntegerType(), False),
                    StructField("price", DoubleType(), False),
                ]
            ),
            False,
        ),
    ]
)

data = [
    (
        1,
        "Иван Петров",
        datetime.strptime("2023-09-15", "%Y-%m-%d").date(),
        ("Ноутбук", 1, 999.99),
    ),
    (
        2,
        "Анна Сидорова",
        datetime.strptime("2023-09-16", "%Y-%m-%d").date(),
        ("Смартфон", 2, 599.50),
    ),
    (
        3,
        "Елена Иванова",
        datetime.strptime("2023-09-17", "%Y-%m-%d").date(),
        ("Наушники", 3, 79.99),
    ),
    (
        4,
        "Анна Козлова",
        datetime.strptime("2023-09-18", "%Y-%m-%d").date(),
        ("Смартфон", 1, 699.99),
    ),
    (
        5,
        "Петр Смирнов",
        datetime.strptime("2023-09-19", "%Y-%m-%d").date(),
        ("Планшет", 1, 449.99),
    ),
]

df = spark.createDataFrame(data, schema)

df_sorted_by_date = df.sort(col('order_date').desc())
df_sorted_by_price = df.sort(col('items')['price'].asc())
df_sorted_by_name_quantity = df.orderBy(col('customer_name').asc(), col('items')['quantity'].desc())
df_sorted_by_total_cost = df.orderBy((col('items')['quantity'] * col('items')['price']).desc())
df_sorted_by_product_date = df.orderBy(col('items')['product_name'], col('order_date').desc())

df_sorted_by_date.show()
df_sorted_by_price.show()
df_sorted_by_name_quantity.show()
df_sorted_by_total_cost.show()
df_sorted_by_product_date.show()

spark.stop()
