# Tema5LinuxPython

Homework nr. 5 for my Linux+Python University Class. The following documentation is in Romanian language.

## Cuprins

[1. Module de instalat](README.md#Module-de-instalat)

[2. Executarea programului](README.md#Executarea-programului)

[3. Explicatii cod](README.md#Explicatii-cod)

[4. Referinte](README.md#Referinte)

## Module de instalat
Pentru ca acest program sa functioneze normal, trebuie sa va asigurati ca aveti instalate modulele: **tkinter**, **pandas** si **matplotlib**.

## Executarea programului
Pentru a vedea rezolvarea temei, trebuie exectuat fisierul *main.py*. Se va deschide o interfata GUI prin care se poate alege rezolvarea la problema dorita. 

Problema 1 are 2 intefete. Interfata GUI si interfata CMD. Interfata GUI este cea default. Prin interfata GUI se pot creea obiecte de tip Employee si Manager si se pot afisa datele necesare. Prin interfata CMD sunt obiecte deja create si se vor afisa datele necesare.

Problema 2 doar afiseaza graficele facute prin matplotlib.

## Explicatii cod
Pe langa comentariile din fisierele cod, o sa mai pun niste explicatii aici.

In ambele probleme sunt cerinte care trebuie indeplinite in functie de numerele X si Y.

***X = numarul de litere din (toate) prenumele studentului (inclusiv cratime)***
In cazul meu, X = nr(Iulian-Evelin) = 13

***Y = numarul de litere din (toate) numele studentului (inclusiv cratime)***
In cazul meu, Y = nr(Geoanca) = 7

Fisierul main este cel care selecteaza ce problema trebuie sa fie rezolvata. Se creeaza o fereastra Tkinter (wins), 2 variabile pentru titlu (text_nume_tema) si text (setari_text). Se creeaza un label cu titlul si 2 butoane care fac selectia dintre probleme.

Problema 1 este rezolvata in 2 feluri, cu GUI si fara GUI (cmd).<br>
In varianta cu CMD se creeaza clasa *Manager* cu aditile noi care o deosebeste de clasa *Employee* si se modifica metoda *display_employee*. Dupa care se creeaza 2 obiecte (un obiect e deja creat in *employee.py*). Se afiseaza obiectele folosind metodele lor specifice.<br>
In varianta GUI fisierul *problema1.py* a fost rescris semnificativ. Functiile nefolosite au fost scoase. Functiile de afisare au fost refacute pentru a afisa datele intr-un text field. GUI-ul este realizat similar cu cel din *main*. S-au introdus 2 frame-uri in care se pot introduce datele necesare pentru a crea o clasa *Employee* sau *Manager*. Jos este un buton care afiseaza datele stocate.

Problema 2 este realizata folosind modulele **pandas** si **matplotlib**. Pandas este folosit pentru a extrage datele din fisierul *csv*. Matplotlib este folosit pentru a afisa graficile cerute.

## Referinte
[Geeks For Geeks](https://www.geeksforgeeks.org/) si [W3Schools](https://www.w3schools.com/) - resurse indispensabile pentru Python si modulele folosite in rezolvarea problemelor.

[Resurse tkinter CALP](https://ctipub.sharepoint.com/:f:/r/sites/04ettiliettia3s1calp/Class%20Materials/Forms/AllItems.aspx?id=%2Fsites%2F04ettiliettia3s1calp%2FClass%20Materials%2Fgui%5Flocal%5Ftk&p=true&share=cgqppy7MXUK5T56Yd%2DE5dMj8EgUBzKmW%5F9DnCu3%5FDf7t4CETBg) - util pentru GUI-ul realizat pentru tkinter

Am folosit git cu cmd! (foarte des au fost folosite git commit -a -m si git push)
https://www.computerhope.com/issues/ch001927.htm#connect
https://stackoverflow.com/questions/7223462/where-did-git-put-a-clone
Site-uri care m-au ajutat in privinta asta. ~~ignorati ca am scris username-ul de github gresit la commits~~

https://stackoverflow.com/questions/51221730/markdown-link-to-header - util pentru a face acest document mai frumos