from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, avg, count, sum, datediff, current_timestamp,
    when, countDistinct, lag, first
)
from pyspark.sql.window import Window
from pyspark.sql.functions import *

# Читаем данные
users_df = spark.read.csv("s3a://startde-datasets/final_dz/users.csv",
                          header=True, inferSchema=True)
transactions_df = spark.read.csv(
    "s3a://startde-datasets/final_dz/transactions.csv", header=True,
    inferSchema=True)
activity_df = spark.read.csv(
    "s3a://startde-datasets/final_dz/user_activity.csv", header=True,
    inferSchema=True)

# Базовая очистка таблиц
users_clean = users_df.select(
    "user_id",
    "registration_date",
    "last_login_date"
)

transactions_clean = transactions_df.select(
    "user_id",
    "transaction_date",
    "amount",
    "status"
).withColumn('amount', coalesce(col('amount'), lit(0.0))).filter(col('status') == 'completed')

activity_clean = activity_df.select(
    "user_id",
    "timestamp",
    "session_duration",
    "device_type"
).withColumn('device_type', lower(trim(col('device_type')))).withColumn('session_duration', coalesce(col('session_duration'), lit(0.0))).dropDuplicates(['user_id', 'timestamp', 'device_type'])


w = Window.partitionBy('user_id').orderBy('transaction_date')
df_with_intervals = transactions_clean.withColumn('prev_transaction_date', lag('transaction_date').over(w)).withColumn('days_between', datediff(col('transaction_date'), col('prev_transaction_date')))

# Расчёт метрик сессий
session_metrics = activity_clean.groupBy("user_id").agg(
    count("*").alias("total_sessions"),
    round(avg("session_duration"), 2).alias("avg_session_duration"),
    countDistinct("device_type").alias("unique_devices")
)

# Расчёт метрик транзакций
transaction_metrics = df_with_intervals.groupBy("user_id").agg(
    count("*").alias("total_transactions"),
    round(avg("amount"), 2).alias("avg_transaction_amount"),
    round(avg('days_between'), 2).alias('avg_days_between_purchases')
)

# Определение активных пользователей
active_users = activity_clean.groupBy("user_id").agg(
    first("timestamp").alias("last_activity_date")
)

# Сборка финальной витрины
final_df = users_clean.join(
    session_metrics, "user_id", "left"
).join(
    transaction_metrics, "user_id", "left"
).join(
    active_users, "user_id", "left"
)
final_df = final_df.na.fill({'total_transactions': 0, 'avg_transaction_amount': 0.0, 'avg_days_between_purchases': 0})
final_df = final_df.withColumn('is_active', when(col('total_transactions') > 0, True).otherwise(False))

# Пример результата
final_df.show(5)


# Проверки качества данных
def basic_quality_checks(df):
    print("Checking data quality...")
    null_sessions = df.filter(col("total_sessions").isNull()).count()
    null_transactions = df.filter(col("total_transactions").isNull()).count()

    print(f"Found {null_sessions} users without session data")
    print(f"Found {null_transactions} users without transaction data")


basic_quality_checks(final_df)
