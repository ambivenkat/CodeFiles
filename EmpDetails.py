import Employee
import EmployeeNew as EmployeeNew

#main function that does create the employee objects and prints the values
def main():
    emp1 = readEmployee()
    emp2 = Employee.Employee
    emp2 = readEmployee()
    emp3 = Employee.Employee
    emp3 = readEmployee()
    emp4 = readEmployee()
    PrintEmployee(emp1)
    PrintEmployee(emp2)
    PrintEmployee(emp3)
    PrintEmployee(emp4)
    emp5 = EmployeeNew.Employee()
    emp5 = readEmployeeNew()
    PrintEmployee(emp5)
    
#Function that reads an employee's details and returns an object of type Employee
def readEmployee() -> Employee.Employee:
    emp = Employee.Employee()
    print('Please enter Employee Name')
    emp.set_name(input())
    print('Please enter Employee ID number')
    emp.set_IDNumber(input())
    print('Please enter Employee Department')
    emp.set_Department(input())
    print('Please enter Employee Job Title')
    emp.set_JobTitle(input())
    return emp

#Function that reads an employee's details and returns an object of type EmployeeNew
def readEmployeeNew() -> EmployeeNew.Employee:
    emp = EmployeeNew.Employee()
    print('Please enter Employee Name')
    emp.set_name(input())
    print('Please enter Employee ID number')
    emp.set_IDNumber(input())
    print('Please enter Employee Department')
    emp.set_Department(input())
    print('Please enter Employee Job Title')
    emp.set_JobTitle(input())
    return emp

#Function that receives an employee object and prints the objects values
def PrintEmployee(tempEmp):
    print(f"Employee Name :{tempEmp.get_name()}")
    print(f"Employee IDNumber :{tempEmp.get_IDNumber()}")
    print(f"Employee Department :{tempEmp.get_Department()}")
    print(f"Employee Job Title :{tempEmp.get_JobTitle()}")

#Run only when the current file is run directly
if (__name__ == '__main__'):
    main()
    