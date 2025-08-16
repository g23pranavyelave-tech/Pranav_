from pymongo import MongoClient
client = MongoClient('localhost:27017')
db = client.EmployeeData
def read():
   try:
       empCol = db.Employees.find()
       print('\n All data from Employee database\n')
       for emp in empCol:
           print(emp)
   except Exception as e:
       print(str(e))
read()
