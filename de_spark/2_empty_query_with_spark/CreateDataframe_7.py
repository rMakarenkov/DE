# Задачи: https://lab.karpov.courses/learning/1705/module/10246/lesson/75501/204452/1058130/

from pyspark.sql import SparkSession
from pyspark.sql.functions import concat, lit, col, when, coalesce, split, explode

# Создаем SparkSession
spark = SparkSession.builder.appName("ColumnOperations").getOrCreate()

# Создаем DataFrame
data = [
    (1, "Иван Петров", "Москва,Санкт-Петербург", 30, 50000, None),
    (2, "Анна Сидорова", "Казань", 25, 60000, "Менеджер"),
    (3, "Елена Иванова", "Новосибирск,Екатеринбург,Омск", 35, 70000, "Инженер"),
    (4, "Петр Смирнов", None, 40, 80000, "Директор"),
    (5, "Мария Кузнецова", "Владивосток", 28, 55000, None)
]
schema = ["id", "full_name", "cities", "age", "salary", "position"]
df = spark.createDataFrame(data, schema)

print("Исходный DataFrame:")
df.show()

df_greeting = df.withColumn(
    "greeting",
    concat(
        lit("Привет, "), col("full_name"),
        lit("! Ваш ID: "), col("id").cast("string")
    )
)
df_salary_grade = df.withColumn(
    "salary_grade",
    when(col('salary') > 60000, 'Высокая')
    .when((col('salary') >= 50000) & (col('salary') <= 60000), 'Средняя')
    .when(col('salary') < 50000, 'Низкая')
)
df_employee_info = df.withColumn('employee_info', coalesce('position', lit('Сотрудник')))
df_exploded_cities = df.withColumn('temp', split(col('cities'), ',')).select('*', explode('temp').alias('city')).drop(
    'temp')
df_age_group = df.withColumn('age_group', when(
    (col('age') >= 18) & (col('age') <= 30), lit('18-30')).when((col('age') >= 31) & (col('age') <= 50),
                                                                lit('31-50')).when(col('age') >= 51, lit('51+'))
                             )

df_greeting.show()
df_salary_grade.show()
df_employee_info.show()
df_exploded_cities.show()
df_age_group.show()
