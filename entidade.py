from abc import ABC, abstractmethod

class Entidade(ABC):
    """
    Classe base abstrata para todas as entidades vivas do jogo (Jogador e Monstro)
    Define os atributos e métodos comuns.
    """

    def __init__(self, nome: str, pontos_de_vida: int, forca: int):
        self.nome = nome
        # ENCAPSULAMENTO: Atributos prefixados com '_' são "privados" por convenção.
        self._pontos_de_vida = pontos_de_vida
        self._forca = forca
        self.pv_max = pontos_de_vida
    
    # ENCAPSULAMENTO: Usamos um @property para expor os pontos de vida
    # de forma controlada (somente leitura).
    @property
    def pontos_de_vida(self) -> int:
        return self._pontos_de_vida
    
    # ABSTRAÇÃO: Este método DEVE ser implementado pelas classes filhas.
    @abstractmethod
    def atacar(self, alvo: 'Entidade'):
        """Define a lógica de ataque de uma entidade."""
    
    # ENCAPSULAMENTO: Métodos que controlam o estado interno.
    def receber_dano(self, dano: int):
        self._pontos_de_vida -=dano
        if self._pontos_de_vida < 0:
            self._pontos_de_vida = 0
        print(f"{self.nome} recebeu {dano} de dano! Vida restante: {self.pontos_de_vida}")

    def curar(self, quantidade: int):
        self._pontos_de_vida += quantidade
        if self._pontos_de_vida > self.pv_max:
            self._pontos_de_vida = self.pv_max
        print(f"{self.nome} curou {quantidade} de vida! Vida atual: {self.pontos_de_vida}")

    def esta_vivo(self) -> bool:
        return self._pontos_de_vida > 0    