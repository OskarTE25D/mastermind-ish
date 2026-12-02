import random
#funktion-------------------------------------------------------------------------------------------------------------------------
def slumpis(): 
    debug_mode=False
    kod = ""
    #gradval----------------------------------------------------------------------------------------
    while True:
        grad = "".join(input("Välj en svårighetsgrad! ('lätt(1)'/'svår(2)') --> ").lower().split()) #frågar om man vill spela lätta eller svåra versionen
        if grad in ["lätt", "1", "l"]:
            print("Vald grad: Lätt") 
            kod = random.sample(range(1,7), 4) #random.sample ger 4 olika tal mellan 1 till 7 (INTE TILL OCH MED) (random.sample(a, b), k) som en lista
            kod = "".join(map(str, kod)) #konverterar listan till en sträng genom att först ändra varje iteration till en sträng och sedan sätta ihop dem med join
            break
        elif grad in ["svår", "2", "s"]: #samma sak som lätt men utan tal-kontrollen, svårigheten i svår kommer i gissning_svår.py
            print("Vald grad: Svår") 
            for i in range(4):
                kod += str(random.randint(1,6))
            break
        elif grad == "debugmode": #ett mode som visar en koden, vi använde detta bara för att testa saker när vi jobbade.
            print("Debug mode aktiverat")
            debug_mode = True
        else:
            print("Ogiltig inmatning, gör om")
    if debug_mode == True:
        print(f"(Debug mode): koden är {kod}")
    print("")
    #gradval slut-----------------------------------------------------------------------------------
    return kod 
#funktion slut, returnerar både koden och svårighetsgraden för att veta vilken av de 2 funktionerna/filerna vi har som ska anropas