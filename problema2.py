'''
X = numarul de litere din (toate) prenumele studentului (inclusiv cratime)
X = nr(Iulian-Evelin) = 13

Y = numarul de litere din (toate) numele studentului (inclusiv cratime)
Y = nr(Geoanca) = 7
'''

import pandas as pd
import matplotlib.pyplot as plt

def problema2_main():
    df = pd.read_csv('data.csv')#prelucram date cu pandas

    #primul tabel
    df.plot()
    plt.title('Toate valorile')
    plt.show()

    #cel de-al doilea tabel
    df[['Durata', 'Puls', 'Calorii']].head(13).plot()
    plt.title('Primele 13 valori')
    plt.show()

    #cel de-al treilea tabel
    #X%6==1 => albastru, galben Triunghi in sus
    df['Durata'].tail(7).plot(color='blue', marker='^')
    df['Puls'].tail(7).plot(color='yellow', marker='^')
    plt.title('Ultimele 7 valori')
    plt.show()