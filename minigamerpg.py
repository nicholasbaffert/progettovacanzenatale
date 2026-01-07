print("""
Molto tempo fa, in una landa dimenticata dal tempo,
un oscuro male iniziò a diffondersi tra foreste e rovine.


Tre eroi risposero alla chiamata:
un Cavaliere dal cuore d’acciaio,
un Mago custode di antichi incantesimi,
e un Arciere letale come il vento.


Il tuo viaggio sta per cominciare.
Scegli chi guiderà il tuo destino.
""")


import time
import random
cavaliere = {"nome": "Cavaliere", "livello": 1, "hp_max": 80, "hp": 80, "attacco": 30, "denaro": 100, "exp": 0}
mago = {"nome": "Mago", "livello": 1, "hp_max": 110, "hp": 110, "attacco": 10, "denaro": 100, "exp": 0}
arciere = {"nome": "Arciere", "livello": 1, "hp_max": 50, "hp": 50, "attacco": 50, "denaro": 100, "exp": 0}


personaggio_input: str = input(f"Inserisci il personaggio desiderato: {cavaliere['nome']}, {mago['nome']}, {arciere['nome']}: ").strip().capitalize()


personaggi = [cavaliere, mago, arciere]
personaggio_selezionato = {}
for p in personaggi:
    if p["nome"] == personaggio_input:
        personaggio_selezionato = p
        break


print("Azioni disponili: ")
print("1: Trova Oggetto")
print("2: Combatti")
print("3: Inventario")
print("4: Statistiche Personaggio")
print("5: Bossfight")
print("6: Esci")


oggetti_possibili = []
if personaggio_input == cavaliere['nome']:
    oggetti_possibili = [
        {"id": 1, "nome": "Spada", "tipo": "arma", "valore": 20, "rarita": 35, "usato": False},
        {"id": 2, "nome": "Scudo", "tipo": "difesa", "valore": 30, "rarita": 35, "usato": False},
        {"id": 3, "nome": "Lancia", "tipo": "arma", "valore": 30, "rarita": 20, "usato": False},
        {"id": 4, "nome": "Spada nella Roccia", "tipo": "arma", "valore": 50, "rarita": 10, "usato": False},
    ]


if personaggio_input == mago['nome']:
    oggetti_possibili = [
    {"id": 1, "nome": "Bacchetta magica", "tipo": "arma", "valore": 20, "rarita": 35, "usato": False},
    {"id": 2, "nome": "Pozione", "tipo": "difesa", "valore": 30, "rarita": 35, "usato": False},
    {"id": 3, "nome": "Mantello magico", "tipo": "arma", "valore": 30, "rarita": 20, "usato": False},
    {"id": 4, "nome": "Bastone della landa desolata", "tipo": "arma", "rarita": 10, "valore": 50, "usato": False},
]


if personaggio_input == arciere['nome']:
    oggetti_possibili = [
    {"id": 1, "nome": "Fionda", "tipo": "arma", "valore": 10, "rarita": 35, "usato": False},
    {"id": 2, "nome": "Arco debole", "tipo": "arma", "valore": 20, "rarita": 35, "usato": False},
    {"id": 3, "nome": "Mimetizzazione", "tipo": "difesa", "valore": 30, "rarita": 20, "usato": False},
    {"id": 4, "nome": "L arco del re", "tipo": "arma", "valore": 50, "rarita": 10, "usato": False},
]


oggetto_attivo = None
inventario: list[dict] = []


mostri = [
    {"nome": "Goblin", "livello": 1, "hp": 60, "attacco": 20, "exp": 25},
    {"nome": "Golem", "livello": 1, "hp": 150, "attacco": 5, "exp": 50},
    {"nome": "Traditore", "livello": 1, "hp": 70, "attacco": 45, "exp": 50},
    {"nome": "Drago", "livello": 1, "hp": 100, "attacco": 50, "exp": 100},
]


while True:
    azione:int=int(input("Inserisci una azione(1-6): "))
    if azione < 1 or azione > 6:
        print("Azione non valida, riprova.")
        continue
   
    if azione == 1:
        def rarita_testo(valore_rarita):
                if valore_rarita < 11:
                    return "Epica"
                elif valore_rarita < 35:
                    return "Rara"
                else:
                    return "Comune"
               
        def mostra_legenda_oggetti(nome_personaggio, oggetti_possibili):
                print("\n" + "═" * 50)
                print(f"  LEGENDA OGGETTI DISPONIBILI — {nome_personaggio.upper()}")
                print("═" * 50)
                print(f"{'NOME':18} | {'TIPO':7} | {'POTERE':6} | {'RARITA':6}")
                print("-" * 50)
                for i, oggetto in enumerate(oggetti_possibili, start=1):
                    nome = oggetto["nome"].ljust(18)
                    tipo = oggetto["tipo"].capitalize().ljust(7)
                    potere = str(oggetto["valore"]).ljust(6)
                    rarita = rarita_testo(oggetto["rarita"]).ljust(6)
                    print(f"[{i}] {nome} | {tipo} | +{potere} | {rarita}")
                print("═" * 50 + "\n")


        costo_oggetti = 30


        if not oggetti_possibili:
            print("Non ci sono oggetti disponibili per il personaggio selezionato.")
        else:
            print("Gli oggetti sono dei potenti artefatti che migliorano le tue statistiche:")
            mostra_legenda_oggetti(personaggio_selezionato['nome'], oggetti_possibili)


            break_outer_loop = False
            while personaggio_selezionato['denaro'] >= costo_oggetti and not break_outer_loop:
                acquisto_oggetto = input("Vuoi acquistare un oggetto? Si o No: ").strip().capitalize()
                if acquisto_oggetto == "No":
                    print("Hai scelto di non acquistare oggetti.")
                    break
                if acquisto_oggetto == "Si":
                    if oggetto_attivo in inventario:
                        if oggetto_attivo is not None:
                                if oggetto_attivo["tipo"] == "arma":
                                    personaggio_selezionato['attacco'] -= oggetto_attivo['valore']
                                elif oggetto_attivo["tipo"] == "difesa":
                                    personaggio_selezionato['hp_max'] -= oggetto_attivo['valore']
                    personaggio_selezionato['denaro'] -= costo_oggetti
                    print(f"Hai speso {costo_oggetti} monete d'oro, denaro rimanente: {personaggio_selezionato['denaro']}")
                    oggetto_trovato = random.choices(
                        oggetti_possibili,
                        weights=[o["rarita"] for o in oggetti_possibili],
                        k=1
                        )[0]
                    inventario.append(oggetto_trovato)
                    oggetto_attivo = oggetto_trovato


                    if oggetto_trovato["tipo"] == "arma":
                        personaggio_selezionato['attacco'] += oggetto_trovato['valore']
                    elif oggetto_trovato["tipo"] == "difesa":
                        personaggio_selezionato['hp_max'] += oggetto_trovato['valore']
                   
                    if oggetto_trovato["rarita"] < 11:
                        print(f"🌟 Hai trovato un OGGETTO EPICO!: {oggetto_trovato['nome']}")
                    elif oggetto_trovato["rarita"] < 35:
                        print(f"✨ Hai trovato un OGGETTO RARO!: {oggetto_trovato['nome']}")
                    else: print(f"🔹 Hai trovato un OGGETTO COMUNE!: {oggetto_trovato['nome']}")
                   
                    vuole_sostituire = True
                    while vuole_sostituire and personaggio_selezionato['denaro'] >= costo_oggetti:
                        cambio_oggetto = input(f"Vuoi sostituire {oggetto_attivo['nome']} per trovare qualcosa di migliore? Si o No: ").strip().capitalize()
                        if cambio_oggetto == "No":
                            print("Hai scelto di non sostituire l'oggetto.")
                            vuole_sostituire = False
                            break_outer_loop = True
                            break
                   
                        personaggio_selezionato['denaro'] -= costo_oggetti
                        oggetto_attivo = random.choices(
                            oggetti_possibili,
                            weights=[o["rarita"] for o in oggetti_possibili],
                            k=1
                            )[0]
                        inventario.append(oggetto_attivo)


                        if oggetto_trovato is not None:
                            if oggetto_trovato["tipo"] == "arma":
                                personaggio_selezionato['attacco'] -= oggetto_trovato['valore']
                            elif oggetto_trovato["tipo"] == "difesa":
                                personaggio_selezionato['hp_max'] -= oggetto_trovato['valore']


                        if oggetto_trovato in inventario:
                            inventario.remove(oggetto_trovato)
                       
                        print(f"Hai sostituito {oggetto_trovato['nome']} con {oggetto_attivo['nome']}... ")
                        if oggetto_attivo["rarita"] < 11:
                            print(f"🌟 Hai trovato un OGGETTO EPICO!: {oggetto_attivo['nome']}")
                        elif oggetto_attivo["rarita"] < 35:
                            print(f"✨ Hai trovato un OGGETTO RARO!: {oggetto_attivo['nome']}")
                        else:
                            print(f"🔹 Hai trovato un OGGETTO COMUNE!: {oggetto_attivo['nome']}")


                        if oggetto_trovato["id"] == oggetto_attivo["id"]:
                            print("😓 Che sfortuna! Hai trovato di nuovo lo stesso oggetto.")


                        if oggetto_attivo["tipo"] == "arma":
                            personaggio_selezionato['attacco'] += oggetto_attivo['valore']
                        elif oggetto_attivo["tipo"] == "difesa":
                            personaggio_selezionato['hp_max'] += oggetto_attivo['valore']


                           


                        if personaggio_selezionato['denaro'] < costo_oggetti:
                            print("Non hai abbastanza denaro per acquistare o sostituire altri oggetti.")
                            break
##########################################################################################################
    if azione == 2:
        bonus_attacco = 0
        bonus_hp = 0
       
        if oggetto_attivo is None:
            print("Non hai oggetti, combatterai con le tue sole forze!")


        elif oggetto_attivo["tipo"] == "arma":
            bonus_attacco = oggetto_attivo['valore']
            bonus_hp = 0
            print()
            print(f"Ad aiutarti durante il combattimento, {oggetto_attivo['nome']} ti fornisce un bonus di +{bonus_attacco} al tuo attacco!")
            print()


        elif oggetto_attivo["tipo"] == "difesa":
            bonus_hp = oggetto_attivo['valore']
            bonus_attacco = 0
            print()
            print(f"Ad aiutarti durante il combattimento, {oggetto_attivo['nome']} ti fornisce un bonus di +{bonus_hp} alla tua difesa!")
            print()
       
        indice_mostri = random.randint(0, len(mostri) - 1)
        mostro_trovato = mostri[indice_mostri].copy()
        print(f"Hai incontrato {mostro_trovato['nome']}")
        print(f"Statistiche {mostro_trovato['nome']}: Hp: {mostro_trovato['hp']}, Attacco: {mostro_trovato['attacco']}")


       
        combattimento:str=input("Vuoi affrontarlo? Si|Fuggi (-20 denaro): ").strip().capitalize()
        if combattimento == "Si":
            print()
            print("⚔️ Inizia il combattimento!")
            print()
           
            while mostro_trovato['hp'] > 0 and personaggio_selezionato['hp'] > 0:
               
                mostro_trovato['hp'] = mostro_trovato["hp"] - personaggio_selezionato['attacco']
                print(f"Hai danneggiato {mostro_trovato['nome']}, hp mostro: {mostro_trovato['hp']}")
                time.sleep(1.5)
                   
                if mostro_trovato["hp"] <= 0:
                    ricompensa: int = random.randint(20, 50)
                    print()
                    print(f"Hai sconfitto il mostro!, {mostro_trovato['nome']} aveva del denaro: {ricompensa} monete d'oro")
                    personaggio_selezionato['denaro'] += ricompensa
                    print(f"exp guadagnata: {mostro_trovato['exp']}!")
                    personaggio_selezionato['exp'] += mostro_trovato['exp']
                    print(f"exp mancante per il prossimo livello: {100 - personaggio_selezionato['exp']}")
                    break


                personaggio_selezionato['hp'] = personaggio_selezionato["hp"] - mostro_trovato['attacco']
                print(f"{mostro_trovato['nome']} ti ha attaccato!, hp giocatore: {personaggio_selezionato['hp']}")
                print()
                time.sleep(0.5)


                if personaggio_selezionato['hp'] <= 0:
                    print()
                    print(f"{mostro_trovato['nome']} ha avuto la meglio su di te, sei stato sconfitto.. ")
                    print(f"{mostro_trovato['nome']} ti ha rubato 30 monete d'oro")
                    personaggio_selezionato['denaro'] -= 30
                    break


                print("----- NUOVO ROUND -----")
                time.sleep(2.5)


        if personaggio_selezionato["exp"] >= 100:
            personaggio_selezionato["livello"] += 1
            personaggio_selezionato["exp"] = 0
            personaggio_selezionato["hp_max"] += 20
            personaggio_selezionato["attacco"] += 10
            print("⬆️  Sei salito di livello! Le tue statistiche sono aumentate.")
            time.sleep(1)


        personaggio_selezionato['hp'] = personaggio_selezionato['hp_max']
        print()
        print("💤 Ti riposi dopo la battaglia. HP ripristinati!")


        if combattimento == "Fuggi":
            personaggio_selezionato['denaro'] -= 20
            print(f"Sei fuggito con successo, ma devi essere inciampato e hai smarrito 20 monete d'oro, denaro rimanente: {personaggio_selezionato['denaro']}")


##########################################################################################################


    if azione == 3:
        print()
        print("Inventario:")
        print(f"Denaro: {personaggio_selezionato['denaro']} monete d'oro")
        print()
        if oggetto_attivo is not None:
            rarita = rarita_testo(oggetto_attivo["rarita"])
            print(f"- {oggetto_attivo['nome']} | Tipo: {oggetto_attivo['tipo']} | Potere: {oggetto_attivo['valore']} | Rarità: {rarita}")
        else:
            print("Non hai oggetti attivi.")
        print()
           


##########################################################################################################    


    if azione == 4:
        print("Statistiche Personaggio:")
        print(f"\tNome: {personaggio_selezionato['nome']}")
        print(f"\tLivello: {personaggio_selezionato['livello']}")
        print(f"\tHp: {personaggio_selezionato['hp_max']}")
        print(f"\tAttacco: {personaggio_selezionato['attacco']}")


##########################################################################################################
   
    if azione == 5:
        tenebroth = {"nome": "Tenebroth", "livello": 10, "hp": 500, "attacco": 45}
        if personaggio_selezionato["livello"] < 3:
            print("Devi essere almeno al livello 3 per affrontare il boss finale. Continua a combattere e migliorare il tuo personaggio!")
            continue
        print(f"Stai per avventurarti in un mondo oscuro. \n⚠️ AVVISO ⚠️ Tenebroth possiede le seguenti statistiche: {tenebroth['hp']} HP, {tenebroth['attacco']} Attacco")
        risposta = input("Vuoi davvero affrontarlo? Si|No: ").strip().capitalize()
        if risposta != "Si":
            print("Saggio, torna quando sarai più forte.")
            continue
        else:
            print("Vedo che hai preso la tua decisione...")
            time.sleep(2)
            print("""Davanti a te si erge Tenebroth, Signore delle Tenebre, padrone delle ombre e delle creature corrotte.""")
            time.sleep(3)
            print("Ogni attacco e ogni scelta saranno messi alla prova solo il più coraggioso potrà sopravvivere alla sua oscurità.")
            time.sleep(3)
            print()
            print("Ecco come funzionera la battaglia contro Tenebroth...")
            time.sleep(2)
            print()
            print("A turni, tu e Tenebroth lancerete un dado a 100 facce. chi ottiene il punteggio più alto attaccherà l'altro, infliggendo danni pari al proprio attacco, mentre l'altro subirà il danno, in caso di pareggio nessuno attacca.")
            input("Premi invio per continuare...")
            time.sleep(1)
            print("Se il risultato del dado e un multiplo di 10, recupererai n.Hp pari a due attacchi di Tenebroth.")
            input("Premi invio per continuare...")
            time.sleep(1)
            print("Tuttavia, se Tenebroth lo ottiene, infliggerà un attacco critico che infligge il doppio del suo attacco.")
            input("Premi invio per continuare...")
            time.sleep(1)
            print("Tra 10 secondi inizierà la battaglia, Ti consiglio di salutare un ultima volta i tuoi cari...")
            time.sleep(10)
            print()
            print("⚔️ Inizia il combattimento contro Tenebroth! ⚔️")
            time.sleep(2)
            while tenebroth['hp'] > 0 and personaggio_selezionato['hp'] > 0:
                dado_giocatore = random.randint(1,100)
                dado_boss = random.randint(1,100)
                print(f"Hai lanciato il dado e... hai ottenuto {dado_giocatore}")
                print()
                time.sleep(1)
                print(f"Tenebroth ha lanciato il dado e... ha ottenuto {dado_boss}")
                time.sleep(3.5)


                if dado_giocatore > dado_boss:
                    print()
                    print("Hai il punteggio più alto!")
                    time.sleep(1)
                    tenebroth['hp'] -= personaggio_selezionato['attacco']
                    print(f"Tenebroth subisce un tuo attacco, hp rimasti: {tenebroth['hp']}")
                    print()
                    if dado_giocatore % 10 == 0:
                        heal = tenebroth['attacco'] * 2
                        personaggio_selezionato['hp'] += heal
                        time.sleep(1)
                        print(f"🎉 Hai ottenuto un bonus di guarigione! Hai recuperato {heal} HP.")
                elif dado_boss > dado_giocatore:
                    print()
                    print("Tenebroth ha il punteggio più alto...")
                    time.sleep(1)
                    if dado_boss % 10 == 0:
                        print("Accidenti preparati...")
                        time.sleep(1)
                        danno = tenebroth['attacco'] * 2
                        print("💥 COLPO CRITICO DI TENEBROTH!")
                    else:
                        danno = tenebroth['attacco']
                    personaggio_selezionato['hp'] -= danno
                    print(f"Tenebroth sferra un attacco!, hp rimamenti: {personaggio_selezionato['hp']}")
                    print()
                else:
                    print("Pareggio! Nessuno attacca questo turno.")


                time.sleep(2)


                if tenebroth['hp'] <= 0:
                    print("Le ombre si dissolvono e Tenebroth cade sconfitto ai tuoi piedi...")
                    time.sleep(5)
                    print("La sua oscurità non ha più potere su queste terre, e la luce torna a brillare tra le rovine.\nIl tuo coraggio e la tua forza hanno cambiato il destino di questo mondo. Gli abitanti delle terre dimenticate possono finalmente uscire di casa senza paura… grazie a te, Eroe.\n\nOgni leggenda ha bisogno di un protagonista, e oggi sei stato tu a scrivere la tua. ⚔️✨")
                    time.sleep(1)
                    print("Giocatore ottiene 1000 monete d'oro e Sale di 5 livelli!")
                    personaggio_selezionato['denaro'] += 1000
                    personaggio_selezionato['livello'] += 5
                    break


                if personaggio_selezionato['hp'] <= 0:
                    print("..... ")
                    time.sleep(5)
                    print("💀 Tenebroth ha avuto la meglio su di te. Riprova quando sarai piu forte...")
                    break
       




##########################################################################################################


    if azione == 6:
        print("L avventura sembra terminare qui, ci vedremo durante una nuova sfida, arrivererci giocatore! ")
        break
   
##########################################################################################################
   
    if personaggio_selezionato["denaro"] < 0:
        print()
        print("Questa avventura non è per tutti, vedo che ti sei indebitato, ma non e finita, se rispondi a questa domanda potrai continuare il tuo viaggio, o sara game over.")
        print("Chi domina l arte degli incantesimi?")
        print("Scegli tra: 1. Mago 2. Guerriero 3. Arciere")
        if input("Risposta: ") != "1":
            print("Forse non sei ancora pronto per questa avventura, torna quando sarai piu forte.")
            break
        else: print("La forza non e tutto, la conoscenza e potere, continua il tuo viaggio!")
        personaggio_selezionato["denaro"] += 100
