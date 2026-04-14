# this is the most basic part generating sql (all fixed)

from openai import OpenAI

client = OpenAI(
  api_key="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"
)

completion = client.chat.completions.create(
  model="gpt-4o-mini",
  store=True,
    temperature=0.5,
  messages=[
    {"role": "system", "content": """A SQL Server database has the following tables in it ['dbo.Categories', dbo.CustomerCustomerDemo', dbo.CustomerDemographics', dbo.Customers', dbo.Dates', dbo.Employees', dbo.EmployeeTerritories', dbo.Order Details', dbo.Orders', dbo.Products', dbo.Region', dbo.Shippers', dbo.Suppliers', dbo.sysdiagrams', dbo.Territories', ]
The table 'dbo.Categories' has the following columns ['CategoryID', 'CategoryName', 'Description', 'Picture']
The table 'dbo.CustomerCustomerDemo' has the following columns ['CustomerID', 'CustomerTypeID']
The table 'dbo.CustomerDemographics' has the following columns ['CustomerTypeID', 'CustomerDesc']
The table 'dbo.Customers' has the following columns ['CustomerID', 'CompanyName', 'ContactName', 'ContactTitle', 'Address', 'City', 'Region', 'PostalCode', 'Country', 'Phone', 'Fax']
The table 'dbo.Dates' has the following columns ['date_key', 'DateId', 'Year', 'Month', 'Month Name', 'Date Display', 'Week Number', 'Day Number']
The table 'dbo.Employees' has the following columns ['EmployeeID', 'LastName', 'FirstName', 'Title', 'TitleOfCourtesy', 'BirthDate', 'HireDate', 'Address', 'City', 'Region', 'PostalCode', 'Country', 'HomePhone', 'Extension', 'Photo', 'Notes', 'ReportsTo', 'PhotoPath']
The table 'dbo.EmployeeTerritories' has the following columns ['EmployeeID', 'TerritoryID']
The table 'dbo.Order Details' has the following columns ['OrderID', 'ProductID', 'UnitPrice', 'Quantity', 'Discount']
The table 'dbo.Orders' has the following columns ['OrderID', 'CustomerID', 'EmployeeID', 'OrderDate', 'RequiredDate', 'ShippedDate', 'ShipVia', 'Freight', 'ShipName', 'ShipAddress', 'ShipCity', 'ShipRegion', 'ShipPostalCode', 'ShipCountry']
The table 'dbo.Products' has the following columns ['ProductID', 'ProductName', 'SupplierID', 'CategoryID', 'QuantityPerUnit', 'UnitPrice', 'UnitsInStock', 'UnitsOnOrder', 'ReorderLevel', 'Discontinued']
The table 'dbo.Region' has the following columns ['RegionID', 'RegionDescription']
The table 'dbo.Shippers' has the following columns ['ShipperID', 'CompanyName', 'Phone']
The table 'dbo.Suppliers' has the following columns ['SupplierID', 'CompanyName', 'ContactName', 'ContactTitle', 'Address', 'City', 'Region', 'PostalCode', 'Country', 'Phone', 'Fax', 'HomePage']
The table 'dbo.sysdiagrams' has the following columns ['name', 'principal_id', 'diagram_id', 'version', 'definition']
The table 'dbo.Territories' has the following columns ['TerritoryID', 'TerritoryDescription', 'RegionID']
Table Joins
Column 'CustomerTypeID' in the table 'CustomerCustomerDemo' joins to column 'CustomerTypeID' in 'dbo.CustomerDemographics'
Column 'CustomerID' in the table 'CustomerCustomerDemo' joins to column 'CustomerID' in 'dbo.Customers'
Column 'ReportsTo' in the table 'Employees' joins to column 'EmployeeID' in 'dbo.Employees'
Column 'EmployeeID' in the table 'EmployeeTerritories' joins to column 'EmployeeID' in 'dbo.Employees'
Column 'TerritoryID' in the table 'EmployeeTerritories' joins to column 'TerritoryID' in 'dbo.Territories'
Column 'OrderID' in the table 'Order Details' joins to column 'OrderID' in 'dbo.Orders'
Column 'ProductID' in the table 'Order Details' joins to column 'ProductID' in 'dbo.Products'
Column 'CustomerID' in the table 'Orders' joins to column 'CustomerID' in 'dbo.Customers'
Column 'EmployeeID' in the table 'Orders' joins to column 'EmployeeID' in 'dbo.Employees'
Column 'ShipVia' in the table 'Orders' joins to column 'ShipperID' in 'dbo.Shippers'
Column 'CategoryID' in the table 'Products' joins to column 'CategoryID' in 'dbo.Categories'
Column 'SupplierID' in the table 'Products' joins to column 'SupplierID' in 'dbo.Suppliers'
Column 'RegionID' in the table 'Territories' joins to column 'RegionID' in 'dbo.Region'"""
     },
      {"role":"system","content":"All data should be restricted to the 'Camberage' RegionDescription"},
        {"role":"system","content":"Any response should only include sql syntax"},

      {"role":"user", "content":"Write a SQL Query which shows sales for last month"}
  ]
)

print(completion.choices[0].message)
print(completion.choices[0].message.content)
