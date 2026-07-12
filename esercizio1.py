
#dichiarazione delle variabili input
# eta dichiarata come numero intero e non come stringa
nome = input("Come ti chiami? ")
eta = int (input("Quanti anni hai? "))
citta = input("Da dove vieni? ")

#output con concatenzione degli input
print ("Ciao " + nome + "!")
print ("Hai ", eta , " e vieni da " + citta+".")

# logica condizionale if/elif/else
if  eta <18:
    print("Sei minorenne")
elif eta <65:
    print("Sei maggiorenne")
else :eta > 65
print("sei un vecchiaccio")