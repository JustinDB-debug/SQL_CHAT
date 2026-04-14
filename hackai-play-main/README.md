# hackai-play
Play section for ai hackathon AI

This repo is for tools associated with our hackathon.  Specificaly, settting up and playing with tools we may need.


## Directories
### sample-databases

This folder contains scripts for database setup (pubs and northwind).  
Copied from https://github.com/microsoft/sql-server-samples/tree/master/samples/databases/northwind-pubs 

### python-samples 
This folder contains a working area for python code (demos and working areas).

## AI Prompting
Its important to make sure we prompt the AI Correctly.  Condier the following prompts
```A MYSQL databse has the following tables in it ['Customers', 'Orders']
The table 'Customers' has the following columns ['Customer Name', 'Customer ID', 'Customer State']
The table 'Orders' has the following columns ['CustID', 'SalesDate', 'Quantity', 'Amount']
Table Joins 
'Customer ID' in 'Customers' joins to 'CustID' in 'Orders'

The term 'Sales' referes to 'Quantity' in 'Orders'
The term 'Value' referes to 'Amount' in 'Orders'

Write an sql query which shows the top 5 customers by name based on amount of sales.
```
Specifying MYSQL changes the syntax to 'LIMIT 5' rather than the SQL Variant which uses 'TOP'