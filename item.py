from abc import ABC, abstractmethod
from entidade import Entidade # Busca o que é uma entidade


class Item(ABC):
    """"
    Classe base abstrata para todos os itens que podem ser usados.
    """

    def __init__(self, nome: str, descricao: str):
        self.nome = nome
        self.descricao = descricao

    
    @abstractmethod
    def usar(self, alvo: Entidade):
        print(f"{alvo.nome} usa {self.nome}...")
        pass

class PocaoDeCura(Item): #Herança
    """
    Implementação concreda de um Item
    """
    def __init__(self):
        super().__init__(
            nome="Poçãp de Cura",
            descricao="Restaura 20 pontos de vida."
        )
        self.cura = 20

    def usar(self,alvo: Entidade):
        super().usar(alvo)
        alvo.curar(self.cura)
        