# Задачи:
# 1. Подсчитайте общее количество заказов для каждого клиента (total_orders), сохраните в df_orders_per_customer и напечатайте содержимое.
# 2. Найдите суммарную стоимость заказов по каждой категории товаров (total_value), сохраните в df_total_by_category и напечатайте содержимое.
# 3. Определите средний чек заказа для каждого дня (average_check), сохраните в df_avg_check_per_day и напечатайте содержимое.
# 4. Выявите топ-3 самых продаваемых товара (по количеству), назовите колонку - total_quantity, отсортируйте по убыванию и сохраните в df_top_products и напечатайте содержимое.
# 5. Рассчитайте процентное соотношение заказов по способам доставки (percentage), округлите до двух знаков и сохраните в df_delivery_percentage и напечатайте содержимое. Ожидаемые колонки — delivery_method, order_count, percentage. Результат отсортируйте по delivery_method.

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, sum, avg, desc, round, percent_rank, lit


# Создаем SparkSession
spark = SparkSession.builder.appName("DataFrameGroupingAggregation").getOrCreate()

# Создаем расширенный DataFrame с данными о заказах
data = [
    (1, "Иван Петров", "2023-09-15", "Ноутбук", "Электроника", 1, 999.99, "Курьер"),
    (2, "Анна Сидорова", "2023-09-16", "Смартфон", "Электроника", 2, 599.50, "Самовывоз"),
    (3, "Елена Иванова", "2023-09-17", "Наушники", "Аксессуары", 3, 79.99, "Почта"),
    (4, "Анна Козлова", "2023-09-18", "Смартфон", "Электроника", 1, 699.99, "Курьер"),
    (5, "Петр Смирнов", "2023-09-19", "Планшет", "Электроника", 1, 449.99, "Самовывоз"),
    (6, "Иван Петров", "2023-09-20", "Чехол", "Аксессуары", 2, 19.99, "Почта"),
    (7, "Анна Сидорова", "2023-09-20", "Зарядное устройство", "Аксессуары", 1, 29.99, "Самовывоз"),
    (8, "Елена Иванова", "2023-09-21", "Смартфон", "Электроника", 1, 799.99, "Курьер")
]

schema = ["order_id", "customer_name", "order_date", "product_name", "category", "quantity", "price", "delivery_method"]
df = spark.createDataFrame(data, schema)

df_orders_per_customer = df.groupBy('customer_name').agg(
    count('*').alias('total_orders')
)
df_total_by_category = df.groupBy('category').agg(
    sum(col('quantity') * col('price')).alias('total_value'),
)
df_avg_check_per_day = df.groupBy('order_date').agg(
    avg(col('quantity') * col('price')).alias('average_check')
)
df_top_products = df.groupBy('product_name').agg(
    sum('quantity').alias('total_quantity'),
).orderBy(col('total_quantity').desc()).limit(3)

total_order = df.count()

df_delivery_percentage = df.groupBy('delivery_method').agg(
    count('*').alias('order_count')
).withColumn('percentage', round((col('order_count') / total_order) * 100, 2)).orderBy('delivery_method')

df_orders_per_customer.show()
df_total_by_category.show()
df_avg_check_per_day.show()
df_top_products.show()
df_delivery_percentage.show()

spark.stop()
