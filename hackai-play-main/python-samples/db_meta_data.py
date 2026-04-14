# The purpose of this file is to generate the file for database meta data

from sqlalchemy import create_engine, inspect
e = create_engine("mssql+pyodbc://northwind:northwind123@192.168.1.61,5556/northwind?driver=ODBC+Driver+17+for+SQL+Server")
db_type = "SQL Server"

output = open("../python-code/db_meta.dat", 'w')

i = inspect(e)
schemas = i.get_schema_names()

# Generate the table names
output.write(f"A {db_type} database has the following tables in it ['")
for schema in schemas:
    tables = i.get_table_names(schema=schema)
    for ctr in range(0, len(tables)):
        output.write(f"[{schema}].[{tables[ctr]}]'")
        if ctr != len(tables):
            output.write(", ")
output.write("]\n")

# generate the table_names with col_names
for schema in schemas:
    tables = i.get_table_names(schema=schema)
    for table in tables:

        cols = i.get_columns(table_name=table, schema=schema)
        col_names = []
        for c in cols:
            col_names.append(c["name"])

        output.write(f"The table '[{schema}].[{table}]' has the following columns {col_names}\n")


# generate the FK's
output.write("Table Joins\n")
for schema in schemas:
    tables = i.get_table_names(schema=schema)
    for table in tables:
        fks = i.get_foreign_keys(table_name=table,schema=schema)
        for fk in fks:
            cols_in_base = fk['constrained_columns'][0]
            name = fk['name']
            r_schema = fk['referred_schema']
            r_table = fk['referred_table']
            r_column = fk['referred_columns'][0]
            output.write(f"Column '{cols_in_base}' in the table '{table}' joins to column '{r_column}' in '{r_schema}.{r_table}'\n")

output.close()