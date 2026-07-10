#tipi di dato

#striga --> elemeto composto da più caratteri, anche una frase
x = "Hello word!"

#intero --> numero intero
x = 20

#float --> numero decimale semplice
x = 3.14

#bool --> booleano, il valore della variabile può essere solo Vero/Falso
x = False

#list --> lista di più elemeti
x = ("banane", "mele","arancie")

#dizionario --> associazione chiave/valore
persona =  {"nome":"Mirko", "eta":"33", "Ctta":"Milano"}

#questa struttura specifica immediatamente la tipologia del dato voluta
#in alternativasi può omettere

#---ESERCIZIO---

#Chiedi nome eta e altezza dell'Utente 
nome = str(input("Come ti chiami?"))
eta = int (input("Quanti anni hai?"))
altezza =float (input("Quanto sei alto"))

#stampa il tipo di ogni variabile
print (type(nome))
print (type(eta))
print (type(altezza))

#crea una lista di linguaggi preferiti
lista=("Python","C++", "Java", "Javascript")
print ("sto imparando diversi linguaggi di programmazione")
print ("il primo è " + lista[0])

#crea un dizionario le tue info
utente = {"nome": nome, "eta": eta, "altezza": altezza}
print("le informazioni in mio possesso sono: ", utente)

