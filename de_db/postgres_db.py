import psycopg2
import pandas as pd
import datetime

data_1 = datetime.datetime(2017, 8, 16, 6,35, tzinfo=datetime.timezone.utc)

query = """SELECT * FROM bookings.flights WHERE flight_id > %s AND flight_id < %s""" % ('100', '200')

conn = psycopg2.connect("postgresql://roman_makarenkov_ksa5348:wepkKhdZxFLutcSEWB5NB6QG@startde.postgres.karpov.courses:5432/startde2")
cursor = conn.cursor()
cursor.execute(query)
print(cursor.rowcount)
print(cursor.description)
print(cursor.fetchone())
