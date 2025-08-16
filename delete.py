from pymongo import MongoClient
client=MongoClient('localhost:27017')
db=client.EmployeeData
def delete():
   try:


       criteria=input("\n Enter employee name to delete:\n")


       db.Employees.delete_many({"name":criteria})
       print("\n Record delete Successfully!!!\n")


   except Exception as e:
       print(str(e))
delete()
