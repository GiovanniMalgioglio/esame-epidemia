from typing import Tuple, List, Optional
from place import Place, Town, Hub

class EpidemicSimulator:
    def __init__(self):
        self._diz_luogo = {}
        self._next = {}
        

    
    # R1
    def add_town(self, name: str, population: int, immunity: int) -> None: 
        self._diz_luogo[name] = Town(name,population,immunity)
    def add_hub(self, name: str, population: int, immunity: int) -> None: 
        self._diz_luogo[name] = Hub(name,population,immunity)

    def get_place(self, name: str) -> Place: 
        return self._diz_luogo[name]

    # R3
    # formula_intensita_2= intensity_next = intensity_current * attenuation.
    def set_next(self, place: str, next_place: str, attenuation: float) -> None: 
        luogo1 = self._diz_luogo[place]
        luogo2 = self._diz_luogo[next_place]

        self._next[place] = (luogo2,attenuation) #associo subito il mio place con luogo2 e la sua attenuazione

        intensity_current = luogo1.intensity
        intensity_next = intensity_current * attenuation

        luogo2.simulate_infections(intensity_next)


    def get_next(self, place: str) -> Optional[Tuple[Place, float]]: 
        if place in self._next:
            return self._next[place]
        return None


    # R4
    def get_affected(self, start_place: str) -> List[Place]: 
        lista = []
        luogo_corrente = start_place
    

        # self._next = { "nome_luogo" : (luogo_successivo, attenuazione) }
        while luogo_corrente in self._next:
            prossimo,attenuazione = self._next[luogo_corrente]
            lista.append(prossimo)
            luogo_corrente = prossimo.name
        
        return lista
        
    # Restituisce la somma dei contagi stimati lungo il percorso, 
    # tenendo conto dell’attenuazione ad ogni passaggio.
    def get_total_infections(self, start_place: str, intensity: float) -> float: 
        totale = 0.0
        luogo_corrente = start_place
        instensita_corrente = intensity

        while luogo_corrente in self._next:
            prossimo,attenuazione = self._next[luogo_corrente]

            #calcolo contagi
            infezioni = prossimo.simulate_infections(instensita_corrente)
            totale += infezioni

            #aggiorno intensita tenendo conto dell attenuazione
            instensita_corrente *= attenuazione

            #passo al prossimo luogo
            luogo_corrente = prossimo.name
        
        return totale
            



    # R5
    def add_place(self, to_insert: str, place_before: str, attenuation: float) -> None:
        pass
