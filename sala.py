from typing import Optional, Dict
from monstro import Monstro
from item import Item
from equipamento import Arma

class Sala:
    """
    Representa um local no mapa.
    Demonstra COMPOSIÇÃO: A Sala "tem" monstros, itens e saídas.
    """
    def __init__(self, nome: str, descricao: str):
        self.nome = nome
        self.descricao = descricao
        self.saidas: Dict[str, 'Sala'] = {} # Ex: {'norte': sala_corredor}
        self.monstro: Optional[Monstro] = None
        self.item_no_chao: Optional[Item | Arma] = None # Pode ter um item OU arma

    def adicionar_saida(self, direcao: str, sala: 'Sala'):
        self.saidas[direcao] = sala

    def descrever(self):
        print(f"\n--- {self.nome} ---")
        print(self.descricao)
        if self.monstro and self.monstro.esta_vivo():
            print(f"Um {self.monstro.nome} selvagem está aqui!")
        if self.item_no_chao:
            print(f"Você vê um item no chão: {self.item_no_chao.nome}.")
        print("Saídas disponíveis:", ", ".join(self.saidas.keys()))