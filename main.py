#pre_game_things---------------------------
from intro import introduktion
from intro import scoreboard
from intro import gamestart
from kod_slump import slumpis
from gissning import gissning_svår
play = True
introduktion()     #print intro via funktion
#pre_game_things slut------------------------

#Spel_loop----------------------------------------------------------------------------------------------
while play == True:

        #Spel_Variabler-----------------------------------------------------------------------
        gissning_lista = ["", "", "", "", "", "", "", "", "", "", "", ""]
        feedback_lista = ["    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    "]
        kod = slumpis()
        #Spel_variabler slut------------------------------------------------------------------


        #spel---------------------------------------------------------------
        gamestart()     #glorified print-statement
        for omgång in range(12):        #12 omgångar
                gissning_lista[omgång], feedback_lista[omgång] = gissning_svår(kod)     
                #gissning_lista[guess] = gissning
                #feedback_lista[guess] = feedback
        
                scoreboard(gissning_lista, feedback_lista)      #printar tabellen med fin formatering, via funktion.

                if gissning_lista[omgång] == kod:
                    print(f"Bra jobbat, du gissade rätt på {omgång + 1} försök!")
                    break
        else:
                print(f"Dåligt jobbat, rätt kod var: {kod}")
        #spel slut----------------------------------------------------------


        #retry---------------------------------------------------------------------
        while True:
                omspel_svar = input("Vill du spela igen? (j/n): ").strip().lower()
                if omspel_svar in ["j", "ja"]:
                        break
                elif omspel_svar in ["n", "nej"]:
                       play = False
                       print("programmet avslutas.")
                       break
                else:
                       print("Ogiltig inmatning, försök igen")
        #retry slut----------------------------------------------------------------

#Spel_loop slut----------------------------------------------------------------------------------------------
                       