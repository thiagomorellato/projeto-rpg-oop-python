from entidade import Entidade

class Monstro(Entidade): # HERANÇA
    """
    Implementação base para monstros.
    """
    def __init__(self, nome: str, pontos_de_vida: int, forca: int, tipo: str):
        super().__init__(nome, pontos_de_vida, forca)
        self.tipo = tipo

    # POLIMORFISMO: Implementação específica do 'atacar' para o Monstro.
    def atacar(self, alvo: Entidade):
        print(f"O {self.nome} ({self.tipo}) ataca {alvo.nome} causando {self._forca} de dano!")
        alvo.receber_dano(self._forca)

# --- Funções "Fábrica" ---
# Isso é um padrão de projeto que ajuda a criar objetos complexos.
def criar_goblin() -> Monstro:
    return Monstro(nome="Goblin", pontos_de_vida=30, forca=5, tipo="Humanóide")

def criar_orc() -> Monstro:
    return Monstro(nome="Orc", pontos_de_vida=60, forca=12, tipo="Humanóide Forte")