from entidade import Entidade
from item import Item, PocaoDeCura
from equipamento import Arma, MAOS_VAZIAS

class Jogador(Entidade): # HERANÇA
    """
    A classe que representa o jogador.
    """
    def __init__(self, nome: str):
        # Chama o construtor da classe pai (Entidade)
        super().__init__(nome=nome, pontos_de_vida=100, forca=10)
        
        # COMPOSIÇÃO: O Jogador "tem um" inventário e uma "arma equipada".
        self.inventario: list[Item] = [PocaoDeCura(), PocaoDeCura()]
        self.arma_equipada: Arma = MAOS_VAZIAS

    # POLIMORFISMO: Implementação específica do 'atacar' para o Jogador.
    def atacar(self, alvo: Entidade):
        dano_total = self._forca + self.arma_equipada.dano_bonus
        print(f"{self.nome} ataca {alvo.nome} com {self.arma_equipada.nome} causando {dano_total} de dano!")
        alvo.receber_dano(dano_total)

    def equipar_arma(self, arma: Arma):
        self.arma_equipada = arma
        print(f"{self.nome} equipou {arma.nome}.")

    def pegar_item(self, item: Item):
        self.inventario.append(item)
        print(f"{self.nome} pegou {item.nome} e guardou no inventário.")

    def usar_item(self, nome_do_item: str):
        for item in self.inventario:
            if item.nome.lower() == nome_do_item.lower():
                # POLIMORFISMO: Chamamos item.usar(), e o Python executa
                # a versão correta (ex: a da PocaoDeCura).
                item.usar(self) 
                self.inventario.remove(item)
                return
        print(f"{self.nome} não tem o item {nome_do_item}.")

    def mostrar_status(self):
        print(f"--- STATUS: {self.nome} ---")
        print(f"PV: {self.pontos_de_vida}/{self.pv_max}")
        print(f"Arma: {self.arma_equipada.nome} (+{self.arma_equipada.dano_bonus} Dano)")
        print("Inventário:")
        if not self.inventario:
            print("  (Vazio)")
        for item in self.inventario:
            print(f"  - {item.nome} ({item.descricao})")
        print("---------------------")