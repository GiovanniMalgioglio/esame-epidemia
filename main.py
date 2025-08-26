from simulation import EpidemicSimulator
from errors import EpidemicException

def main():
    sim = EpidemicSimulator()

    print("=== R1: Luoghi e tipologie ===")
    # Aggiungo Town e Hub
    sim.add_town("Parma", population=200_000, immunity=4)
    sim.add_town("Reggio", population=170_000, immunity=5)
    sim.add_town("Modena", population=185_000, immunity=6)
    sim.add_hub("Malpensa", population=50_000, immunity=7)
    sim.add_hub("Fiumicino", population=60_000, immunity=6)

    # Stampo alcuni __str__
    print(sim.get_place("Parma"))     # "Town Parma"
    print(sim.get_place("Malpensa"))  # "Hub Malpensa"

    print("\n=== R2: Calcolo contagi ===")

    # Imposto funzioni di trasmissione per gli Hub (valori tra 0 e 1)
    f_hub_soft = lambda I: min(1.0, 0.08 * I)    # cresce lentamente con I
    f_hub_strong = lambda I: min(1.0, 0.12 * I)  # un po' più aggressiva

    try:
        # Town NON deve accettare set_transmission_function
        sim.get_place("Parma").set_transmission_function(f_hub_soft)
    except EpidemicException as e:
        print("OK (atteso): Town non supporta set_transmission_function ->", e)

    # Imposto la funzione su Malpensa e Fiumicino
    sim.get_place("Malpensa").set_transmission_function(f_hub_soft)
    sim.get_place("Fiumicino").set_transmission_function(f_hub_strong)

    # Contagi esempio su Town e Hub
    I0 = 8.0
    infections_parma = sim.get_place("Parma").simulate_infections(I0)  # Town: pop * max(I - imm, 0) / 10
    print(f"Infections Parma @I={I0}: {infections_parma:.2f}")

    infections_malpensa = sim.get_place("Malpensa").simulate_infections(I0)  # Hub: pop * f(I) se I > immunity
    print(f"Infections Malpensa @I={I0}: {infections_malpensa:.2f}")

    # Hub senza function -> errore atteso
    sim.add_hub("Linate", population=30_000, immunity=5)
    try:
        sim.get_place("Linate").simulate_infections(I0)
    except EpidemicException as e:
        print("OK (atteso): Hub senza transmission_function ->", e)

    print("\n=== R3: Collegamenti & attenuazione ===")
    # Definisco il percorso:
    # Parma -> Malpensa -> Reggio -> Fiumicino
    # attenuazioni: 0.9, 0.8, 0.7 (intensità si moltiplica ogni step)
    sim.set_next("Parma", "Malpensa", attenuation=0.9)
    sim.set_next("Malpensa", "Reggio", attenuation=0.8)
    sim.set_next("Reggio", "Fiumicino", attenuation=0.7)

    nxt = sim.get_next("Parma")
    print("Next di Parma:", nxt[0], "attenuazione:", nxt[1] if nxt else None)

    print("\n=== R4: Simulazione lungo il percorso ===")
    affected = sim.get_affected("Parma")
    print("Affected order:", " -> ".join(str(p) for p in affected))

    total_inf = sim.get_total_infections("Parma", intensity=8.0)
    print(f"Total infections from Parma @I=8.0: {total_inf:.2f}")
"""
    print("\n=== R5: Inserimenti dinamici nel percorso ===")
    # Caso 1: inserisco nel mezzo (dopo Malpensa inserisco Modena)
    # Regola: Malpensa aveva next=Reggio con attenuazione k_old=0.8
    # Dopo l'inserimento:
    #   Malpensa -> Modena mantiene k_old (=0.8)
    #   Modena   -> Reggio usa la nuova attenuazione passata (es. 0.6)
    sim.add_place(to_insert="Modena", place_before="Malpensa", attenuation=0.6)

    # Verifico la nuova catena e stampo attenuazioni
    print("Percorso dopo inserimento Modena:")
    cursor = sim.get_place("Parma")
    I = 8.0
    chain = [str(cursor)]
    while True:
        nxt = sim.get_next(cursor.name)
        if not nxt:
            break
        nxt_place, att = nxt
        chain.append(f"-({att})-> {nxt_place}")
        cursor = nxt_place
    print(" ".join(chain))

    # Calcolo di nuovo i contagi totali dopo l’inserimento nel mezzo
    total_inf_after_mid = sim.get_total_infections("Parma", intensity=8.0)
    print(f"Total infections after mid insert: {total_inf_after_mid:.2f}")

    # Caso 2: inserisco alla fine (dopo Fiumicino inserisco un nuovo Town Bologna)
    sim.add_town("Bologna", population=390_000, immunity=6)
    sim.add_place(to_insert="Bologna", place_before="Fiumicino", attenuation=0.5)

    print("Percorso dopo inserimento finale (Bologna):")
    cursor = sim.get_place("Parma")
    chain2 = [str(cursor)]
    while True:
        nxt = sim.get_next(cursor.name)
        if not nxt:
            break
        nxt_place, att = nxt
        chain2.append(f"-({att})-> {nxt_place}")
        cursor = nxt_place
    print(" ".join(chain2))

    total_inf_after_end = sim.get_total_infections("Parma", intensity=8.0)
    print(f"Total infections after end insert: {total_inf_after_end:.2f}")
"""

if __name__ == "__main__":
    main()
