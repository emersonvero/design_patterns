from abc import ABC, abstractmethod

class Prato(ABC):
    @abstractmethod
    def apresentar(self):
        pass    
class BigMac(Prato):
    def apresentar(self):
        return "This is the Big Mac, popular in American McDonald's restaurants."
class BigMacItaliano(Prato):
    def apresentar(self):
        return "Questo è il Big Mac Italiano, una variante del classico Big Mac con ingredienti italiani."
    

class McDonaldsFactory(ABC):
    def __init__(self, city, neighborhood, street):
        self.city = city
        self.neighborhood = neighborhood
        self.street = street

    def print_info(self):
        return f"McDonald's located in {self.city}, {self.neighborhood}, {self.street}" 

    @abstractmethod
    def preparar_prato(self):
        pass
    def servir_prato(self):
        prato = self.preparar_prato()
        return prato.apresentar()

class McDonaldsAmericanoFactory(McDonaldsFactory):
    def preparar_prato(self):
        return BigMac()

class McDonaldsItalianoFactory(McDonaldsFactory):
    def preparar_prato(self):
        return BigMacItaliano()
    

if __name__ == "__main__":
    factory_americana = McDonaldsAmericanoFactory(city="New York", neighborhood="Manhattan", street="5th Avenue")
    factory_italiana = McDonaldsItalianoFactory(city="Roma", neighborhood="Trastevere", street="Via del Corso")

    print(factory_americana.print_info())
    print(factory_americana.servir_prato())

    print("---------------------------")

    print(factory_italiana.print_info())
    print(factory_italiana.servir_prato())