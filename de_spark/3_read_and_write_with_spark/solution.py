# Spark connection with S3 options
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import *

# Замените следующие значения на свои credentials
aws_access_key = ""
aws_secret_key = ""
s3_bucket = "startde-datasets"
s3_endpoint_url = "https://s3.lab.karpov.courses"

SPARK_APP_NAME = "TASK1"

JARS = """
/nfs/env/lib/python3.8/site-packages/pyspark/jars/hadoop-aws-3.3.4.jar,
/nfs/env/lib/python3.8/site-packages/pyspark/jars/aws-java-sdk-bundle-1.12.433.jar,
/nfs/env/lib/python3.8/site-packages/pyspark/jars/postgresql-42.7.4.jar
"""

MEM = "512m"
CORES = 1

spark = SparkSession.builder. \
    appName(SPARK_APP_NAME). \
    config("spark.executor.memory", MEM). \
    config("spark.jars", JARS). \
    config("spark.executor.cores", CORES). \
    config("spark.hadoop.fs.s3a.access.key", aws_access_key). \
    config("spark.hadoop.fs.s3a.secret.key", aws_secret_key). \
    config("fs.s3a.endpoint", s3_endpoint_url). \
    config("spark.hadoop.fs.s3a.impl",
           "org.apache.hadoop.fs.s3a.S3AFileSystem"). \
    config("spark.hadoop.fs.s3a.committer.name", "directory"). \
    config("spark.hadoop.fs.s3a.path.style.access", True). \
    config("spark.hadoop.fs.s3a.aws.credentials.provider",
           "org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider"). \
    config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false") . \
    getOrCreate()

df = spark.read.csv("s3a://startde-datasets/shared/orders.csv")
# Задание №1 - прочитать из S3
df.printSchema()
df.count()

# Задание №2 - Записать в S3
prepare_df = df.toDF('id', 'dt', 'value', 'order_status').where(col('order_status') == 'PENDING_PAYMENT')
prepare_df.show()
prepare_df.coalesce(1).write.parquet("s3a://roman-makarenkov-ksa5348/orders_filtered", mode="overwrite")

# Задание №3 - Прочитать из S3 и записать в Postgres
df_3 = spark.read.parquet("s3a://roman-makarenkov-ksa5348/orders_filtered")
df_group = df_3.groupby('value').agg(count('*').alias('count')).where(col('count') > 1).toDF('order_customer_id ', 'order_count')
df_group.show(5)

URL = "jdbc:postgresql://startde.postgres.karpov.courses:5432/startde2"
TABLE = "roman_makarenkov_ksa5348.orders_filtered"

USERNAME = "roman_makarenkov_ksa5348"
PASSWORD = "wepkKhdZxFLutcSEWB5NB6QG"
DRIVER = "org.postgresql.Driver"
"""
Режимы записи:
  - append: добавляет данные
  - overwrite: перезаписывает таблицу
  - ignore: пропускает запись при наличии данных
  - error: выдаёт ошибку при наличии данных
"""
# Базовая запись в PostgreSQL
df_group.write \
  .format("jdbc") \
  .option("url", URL) \
  .option("dbtable", TABLE) \
  .option("user", USERNAME) \
  .option("password", PASSWORD) \
  .option("driver", DRIVER) \
  .mode("overwrite") \
  .save()

# Задание №4
df_s3_4 = spark.read.parquet("s3a://roman-makarenkov-ksa5348/orders_filtered")
df_s3_4.count()

df_pg_4 = spark.read \
   .format("jdbc") \
   .option("url", URL) \
   .option("dbtable", TABLE) \
   .option("user", USERNAME) \
   .option("password", PASSWORD) \
   .option("driver", DRIVER) \
   .load()
df_pg_4.count()

join_df = df_s3_4.join(df_pg_4, 'order_customer_id', 'inner')
join_df.show(5)

task_4_result_table = 'roman_makarenkov_ksa5348.task_4_result_table'
join_df.write.format('jdbc').option("url", URL).option("dbtable", task_4_result_table).option("user", USERNAME).option("password", PASSWORD).option("driver", DRIVER).mode("overwrite").save()

spark.stop()