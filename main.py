#pre_game_things---------------------------
from tryckeriet import introduktion
from tryckeriet import scoreboard
from tryckeriet import gamestart
from kod_slump import slumpis
from gissning import spela
spelar = True   #behöver bara anges en gång, därför utanför loop
introduktion()     #print intro via funktion
#pre_game_things slut------------------------

#Spel_loop----------------------------------------------------------------------------------------------
while spelar == True:

        #Spel_Variabler-----------------------------------------------------------------------
        gissning_lista = ["", "", "", "", "", "", "", "", "", "", "", ""]       #varje index representerar en omgångs drag, samma gäller för feedback lista
        feedback_lista = ["    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    ", "    "]       #blankt utrymme för formateringsunderlättning
        kod = slumpis()
        #definerar variabler som återställs när spelet körs om
        #Spel_variabler slut------------------------------------------------------------------


        #spel---------------------------------------------------------------
        gamestart()     #glorified print-statement
        for omgång in range(12):        #12 omgångar
                gissning_lista[omgång], feedback_lista[omgång] = spela(kod)     #lägger till spelarens drag resp. feedback i två listor vid index av omgången
                #gissning_lista[guess] = gissning
                #feedback_lista[guess] = feedback
        
                scoreboard(gissning_lista, feedback_lista)      #printar tabellen med fin formatering, via funktion.

                if gissning_lista[omgång] == kod:       #om nyaste gissningen är samma som koden vinner du
                    print(f"Bra jobbat, du gissade rätt på {omgång + 1} försök!")
                    break
        else:
                print(f"Dåligt jobbat, rätt kod var: {kod}")
        #spel slut----------------------------------------------------------


        #retry---------------------------------------------------------------------
        while True:
                spela_igen = input("Vill du spela igen? (j/n) --> ").strip().lower()
                if spela_igen in ["j", "ja","1"]:
                        break
                elif spela_igen in ["n", "nej","2"]:
                       spelar = False
                       print("Programmet avslutas.")
                       break
                else:
                       print("Ogiltig inmatning, försök igen")
        #retry slut----------------------------------------------------------------

#Spel_loop slut----------------------------------------------------------------------------------------------
                       