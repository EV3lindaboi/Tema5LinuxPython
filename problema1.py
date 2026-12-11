'''
X = numarul de litere din (toate) prenumele studentului (inclusiv cratime)
X = nr(Iulian-Evelin) = 13

Y = numarul de litere din (toate) numele studentului (inclusiv cratime)
Y = nr(Geoanca) = 7
'''


#from tkinter import * #facem gui frumos pentru problema
import employee

class Manager(employee.Employee):
    mgr_count = 0;  #contor de obiecte create

    def __init__(self, name, salary, tasks, position, department):
        super().__init__(name, salary)
        #self.name = name
        #self.salary = salary
        #self.tasks = {}  # dict with task_name:status
        self.position = position  #Dev, QA, Support, Team Lead, Scrum Master etc
        self.department = "433B_GeoancaIulianEvelin"
        Manager.mgr_count += 1  #la creearea unui obiect creste contorul

    #X % 6 == 1
    # În clasa Manager, modificați metoda ‘display_employee’ a.î. să afișeze doar numele angajatului.
    def display_employee(self):
        print("Name : ", self.name)

    '''
    Creați Y/5 = 1 obiecte ale clasei Manager, fiecare cu cel putin Y/6 = 1 taskuri. Apelați metoda ‘display_employee’ pentru
    toate obiectele din clasa Manager și pentru obiectele din clasa Employee.
    '''

def problema1_main():
    alescu = Manager("Ionel", "5000", {"Verificat developeri":"In desfasurare","Ajutat developeri":"Neterminat"}, position= "Team Lead", department = "433B_GeoancaIulianEvelin")
    alescu.display_employee()
    employee.Employee.display_employee(alescu)

    bisculescu = employee.Employee("Popescu","4000")
    employee.Employee.display_employee(bisculescu)