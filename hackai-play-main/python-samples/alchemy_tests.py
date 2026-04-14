# The purpose of this file is to explore the use alchemy to derive database assets.
# Specifically, we want to derive table and column names and foreign keys

import pyodbc
from sqlalchemy import create_engine, inspect

# constring = "Driver={ODBC Driver 17 for SQL Server};Server=192.168.1.61,5556;Database=northwind;UID=northwind;PWD=northwind123;"

# cxn = pyodbc.connect(constring)

e = create_engine("mssql+pyodbc://northwind:northwind123@192.168.1.61,5556/northwind?driver=ODBC+Driver+17+for+SQL+Server")


i = inspect(e)
#print(i.get_table_names())
#print(i.get_schema_names())
# print(i.get_foreign_keys("master_programs_detail", "dbo"))
schemas = i.get_schema_names()

for schema in schemas:
    tables = i.get_table_names(schema=schema)
    for table in tables:
        print(f"\t{schema}.{table}")

        # cols are a list of properties (eg identity, type, autoincrement, nullable.  For the moment we are only interested in names
        cols = i.get_columns(table_name=table, schema=schema)
        col_names = []
        for c in cols:
            col_names.append(c["name"])
        print(f"\tcolumns -> {col_names}")


        fks = i.get_foreign_keys(table_name=table,schema=schema)

        # for fk's the constrainted_col (or referred col) is a list of columns.  atm we only consider that there can be only 1 value
        for fk in fks:
            cols_in_base = fk['constrained_columns'][0]
            name = fk['name']
            r_schema = fk['referred_schema']
            r_table = fk['referred_table']
            r_column = fk['referred_columns'][0]
            print(f"\t\t{schema}.{table}.{cols_in_base} relates to {r_schema}.{r_table}.{r_column}")



