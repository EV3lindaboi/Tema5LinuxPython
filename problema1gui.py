#problema 1 doar ca varianta gui
from tkinter import *

def problema1_main():
    win1 = Tk()
    text_nume_tema = "CALP Tema 5 - Problema 1"
    setari_text = ("Arial", 16, "bold")
    setari_text2 = ("Arial", 10, "bold")

    win1.title(text_nume_tema)
    win1.geometry('500x650')

    Label(win1, text=text_nume_tema, font=setari_text).pack()

    employee_list = []
    manager_list = []

    #varianta modificata a clasei employee, am mai taiat din ea. folosesc doar ce e necesar pentru tema
    class Employee:
        empCount = 0#contor de obiecte create

        def __init__(self, name, salary):
            self.name = name
            self.salary = salary
            self.tasks = {}
            Employee.empCount += 1 #la creearea unui obiect creste contorul
            employee_list.append(self)

        def display_employee(self):
            T.insert(END, f"[Employee] Name: {self.name}, Salary: {self.salary}\n") #in t o sa se afiseze datele, a se vedea mai jos

    #am facut la fel si pentru manager
    class Manager(Employee):
        mgr_count = 0

        def __init__(self, name, salary, tasks, position, department="433B_GeoancaIulianEvelin"):
            super().__init__(name, salary)
            self.tasks = tasks
            self.position = position
            self.department = department
            Manager.mgr_count += 1
            manager_list.append(self)

        def display_employee(self):
            T.insert(END, f"[Manager] Name: {self.name}\n")

    def adauga_employee():
        nume = entry_emp_nume.get().strip()
        salariu = entry_emp_salariu.get().strip()

        if nume and salariu:
            Employee(nume, salariu).display_employee()
            for e in (entry_emp_nume, entry_emp_salariu):
                e.delete(0, END)
        else:
            T.insert(END, "Eroare: Completeaza numele si salariul pentru Employee!\n")

    def adauga_manager():
        nume = entry_mgr_nume.get().strip()
        salariu = entry_mgr_salariu.get().strip()
        pozitie = entry_mgr_pozitie.get().strip()
        raw_task = entry_mgr_task.get().strip()

        if nume and salariu and pozitie:
            tasks_dict = {}
            if raw_task:
                if ":" in raw_task:
                    t_nume, t_status = raw_task.split(":", 1)
                    tasks_dict[t_nume.strip()] = t_status.strip()
                else:
                    tasks_dict[raw_task] = "New"

            Manager(nume, salariu, tasks_dict, position=pozitie).display_employee()
            for e in (entry_mgr_nume, entry_mgr_salariu, entry_mgr_pozitie, entry_mgr_task):
                e.delete(0, END)
        else:
            T.insert(END, "Eroare: Completeaza nume, salariu si pozitie pentru Manager!\n")

    def afiseaza_toti():
        T.delete("1.0", END)
        T.insert(END, "Lista manageri\n--------------\n")
        for m in manager_list:
            m.display_employee()

        T.insert(END, "\nLista angajati (+ manageri)\n---------------------------\n")
        for e in employee_list:
            Employee.display_employee(e)

    #interfata employee
    frame_emp = LabelFrame(win1, text="Adauga Employee", font=setari_text, padx=10, pady=10)
    frame_emp.pack(fill="x", padx=20, pady=5)

    Label(frame_emp, text="Nume:", font=setari_text2).grid(row=0, column=0, sticky="w")
    entry_emp_nume = Entry(frame_emp, width=30, font=setari_text2)
    entry_emp_nume.grid(row=0, column=1, padx=5, pady=2)

    Label(frame_emp, text="Salariu:", font=setari_text2).grid(row=1, column=0, sticky="w")
    entry_emp_salariu = Entry(frame_emp, width=30, font=setari_text2)
    entry_emp_salariu.grid(row=1, column=1, padx=5, pady=2)

    Button(frame_emp, text="Add Employee", font=("Arial", 12, "bold"), command=adauga_employee).grid(row=2, column=0, columnspan=2, pady=5)

    #interfata manager
    frame_mgr = LabelFrame(win1, text="Adauga Manager", font=setari_text, padx=10, pady=10)
    frame_mgr.pack(fill="x", padx=20, pady=5)

    Label(frame_mgr, text="Nume:", font=setari_text2).grid(row=0, column=0, sticky="w")
    entry_mgr_nume = Entry(frame_mgr, width=30, font=setari_text2)
    entry_mgr_nume.grid(row=0, column=1, padx=5, pady=2)

    Label(frame_mgr, text="Salariu:", font=setari_text2).grid(row=1, column=0, sticky="w")
    entry_mgr_salariu = Entry(frame_mgr, width=30, font=setari_text2)
    entry_mgr_salariu.grid(row=1, column=1, padx=5, pady=2)

    Label(frame_mgr, text="Pozitie:", font=setari_text2).grid(row=2, column=0, sticky="w")
    entry_mgr_pozitie = Entry(frame_mgr, width=30, font=setari_text2)
    entry_mgr_pozitie.grid(row=2, column=1, padx=5, pady=2)

    Label(frame_mgr, text="Task:", font=setari_text2).grid(row=3, column=0, sticky="w")
    entry_mgr_task = Entry(frame_mgr, width=30, font=setari_text2)
    entry_mgr_task.grid(row=3, column=1, padx=5, pady=2)

    Button(frame_mgr, text="Add Manager", font=("Arial", 12, "bold"), command=adauga_manager).grid(row=4, column=0, columnspan=2, pady=5)

    # afisare date
    Button(win1, text="Afiseaza angajatii si managerii", font=setari_text2, command=afiseaza_toti).pack(pady=5)

    T = Text(win1, height=10, width=60, font=setari_text2)
    T.pack(padx=20, pady=10)

    win1.mainloop()