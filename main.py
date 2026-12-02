#imprtera alla roliga grejor som behövs
from intro import introduktion
from intro import scoreboard
from intro import gamestart
from kod_slump import slumpis
from gissning import gissning_svår

play = True

#print intro via funktion
introduktion()

    
#while play==True loop som omringar resten av koden
#kör gissning funktion som tar gissning som input och koden som argument, och returnerar gissningen och feedback
while play == True:
        # Variabler
        gissning_lista = ["", "", "", "", "", "", "", "", "", "", "", ""]
        feedback_lista = ["    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    "]
        kod = slumpis()

        gamestart()

        for guess in range(12):
                gissning, feedback = gissning_svår(kod)
                gissning_lista[guess] = gissning
                feedback_lista[guess] = feedback
        
                scoreboard(gissning_lista, feedback_lista)

    #printar tabellen med fin formatering, via funktion.

    #om man inte har rätt, sänks återstående försök
                if gissning == kod:
                    print(f"Bra jobbat, du gissade rätt på {guess + 1} försök!")
                    break
        else:
                print(f"Dåligt jobbat, rätt kod var: {kod}")
    #fråga om man vill köra igen
        while True:
                omspel_svar = input("Vill du spela igen? (j/n): ").strip().lower()
                if omspel_svar in ["j", "ja"]:
                        break
                elif omspel_svar in ["n", "nej"]:
                       play = False
                       print("Hejdå!")
                       break
                else:
                       print("Ogiltig inmatning, försök igen")


                       