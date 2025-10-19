class Arma:
    """
    Classe simples que representa uma arma.
    Não é um "Item" usável, mas um "Equipamento".
    Demonstra COMPOSIÇÃO (Jogador "tem uma" Arma).
    """
    def __init__(self, nome: str, dano_bonus: int):
        self.nome = nome
        self.dano_bonus = dano_bonus

# Criamos uma arma padrão
MAOS_VAZIAS = Arma(nome="Mãos Vazias", dano_bonus=1)