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
        elif grad in ["svår", "2", "s"]: #samma sak som lätt men koden KAN innehålla samma tal fler gånger
            print("Vald grad: Svår") 
            kod = random.choices(range(1,7), k=4)
            break
        elif grad == "debugmode": #ett mode som visar koden, vi använde detta bara för att testa saker när vi jobbade.
            print("Debug mode aktiverat")
            debug_mode = True
        else:
            print("Ogiltig inmatning, försök igen")
    if debug_mode == True:
        print(f"(Debug mode): koden är {kod}")
    print("")
    #gradval slut-----------------------------------------------------------------------------------
    return kod 
#funktion slut, returnerar koden som anropas i main och används med hjälp av gissning.py-funktionen