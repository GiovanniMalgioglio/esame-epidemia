from abc import ABC, abstractmethod
from typing import Callable, Optional, Tuple
from errors import EpidemicException

# classe astratta dei luoghi comuni
class Place(ABC):
        
    @property
    @abstractmethod
    def name(self) -> str: 
        pass

    @property
    @abstractmethod
    def population(self) -> int: 
        pass

    @property
    @abstractmethod
    def immunity(self) -> int: 
        pass

    @abstractmethod
    def simulate_infections(self, intensity: float) -> float: 
        pass

    @abstractmethod
    def set_transmission_function(self, f: Callable[[float], float]) -> None: 
        pass
    
    @abstractmethod
    def __str__(self) -> str:   # "Town NAME" o "Hub NAME"
        pass


### classi create da me ####

class Town(Place):
    def __init__(self,name,population,immunity):
        self._name = name
        self._population = population
        self._immunity = immunity

        self._intensita = 0

    @property
    def name(self) -> str: 
        return self._name

    @property
    
    def population(self) -> int: 
        return self._population

    @property
    
    def immunity(self) -> int: 
        return self._immunity

    
    def simulate_infections(self, intensity: float) -> float: 
        self._intensita = intensity
        infections = self._population * max(intensity-self._immunity,0)/10
        return infections

    
    def set_transmission_function(self, f: Callable[[float], float]) -> None: 
        raise EpidemicException
    
    @property
    def intensity(self):
        return self._intensita

    def __str__(self) -> str:   # "Town NAME" o "Hub NAME"
        return f"Town {self._name}"
    
class Hub(Place):
    def __init__(self,name,population,immunity):
        self._name = name
        self._population = population
        self._immunity = immunity
        self._trasmission_function = None
        self._intensita = 0

    @property
    def name(self) -> str: 
        return self._name

    @property
    
    def population(self) -> int: 
        return self._population

    @property
    
    def immunity(self) -> int: 
        return self._immunity

    
    def simulate_infections(self, intensity: float) -> float: 
        self._intensita = intensity

        if intensity > self._immunity:
            if self._trasmission_function is None:
                raise EpidemicException
            infections = self._population * self._trasmission_function(intensity)
            return infections
        else:
            return 0

    
    def set_transmission_function(self, f: Callable[[float], float]) -> None: 
        if f is None:
            raise EpidemicException
        self._trasmission_function = f

    @property
    def intensity(self):
        return self._intensita

    
    
    def __str__(self) -> str:   # "Town NAME" o "Hub NAME"
        return f"Hub {self._name}"
