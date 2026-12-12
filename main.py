from tkinter import * #pentru gui
import problema1gui #rezolvare gui pentru problema 1, rezolvare cmd este problema1.py
import problema2

wins = Tk() #fereastra

text_nume_tema = "Geoanca Iulian Evelin - CALP Tema 5"
setari_text = ("Arial", 16, "bold")

wins.title(text_nume_tema)
wins.geometry('400x150')
# titlu fereastra si dimensiuni

titlu = Label(wins, text =text_nume_tema, font=setari_text)
titlu.pack()

butonprob1 = Button(wins, text="Problema 1", font=setari_text, command = problema1gui.problema1_main)
butonprob1.pack(pady=10)

butonprob2 = Button(wins, text="Problema 2", font=setari_text, command = problema2.problema2_main)
butonprob2.pack(pady=10)

wins.mainloop()