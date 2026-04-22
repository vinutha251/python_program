class Employee:
    language="py"  #class attribute
    salary=10000000
    
    #dunder method which is automatically called 
    def _init_(self):
        print("object is created")
    
    # static method   
    def getinfo(self):  #self refers to the instance of the class
        print(f"The language is {self.language}.The salary is{self.salary}")
        
vinu=Employee()
vinu.name="vinu"  #object/instance attribute
vinu.language="Java"
print(vinu.name,vinu.language,vinu.salary)

Employee.getinfo(vinu)

akash=Employee()
akash.name="akash yadav"
print(akash.name,akash.language,akash.salary)
    #here name is object attribute and salary and language are class attribute as they directly belong to the class
    
akash.getinfo()
akash=Employee()