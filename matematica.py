#----operatori base----

#assegnazione delle varibili 

a = 10 ; b = 3

print("addizione", a+b)
print("sottrazione", a-b)
print("moltiplicazione", a*b)
print("sottrazione", a-b)
print("divisione", a/b)
print("divisione intera", a//b) #senza resto
print("modulo", a%b) #SOLO IL RESTO DELLA DIVISIONE 
print("potenza", a**b) 


#calcoli con input inseriti

print("---calcolatrice---")
numero1 = float(input("inserisci il primo numero")) 
numero2= float(input("inserisci il secondo numero"))

print("somma: ", numero1+numero2)
print("sottrazione: ", numero1-numero2)
print("prodotto: ", numero1*numero2)
if numero2 != 0:
    print("divisione: ", numero1/numero2)
else:
    print("impossibile dividere per zero")
    
    
# ARROTONDARE

risultato = 10/3

print("\nRisultato: ", risultato)
print("Arrotondamento a 2 decimi:", round(risultato, 2))

