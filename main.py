from jogador import Jogador
from sala import Sala
from monstro import criar_goblin, criar_orc
from item import PocaoDeCura, Item
from equipamento import Arma

class Jogo:
    """
    Classe principal que orquestra o jogo.
    """
    def __init__(self):
        nome_jogador = input("Digite o nome do seu aventureiro: ")
        self.jogador = Jogador(nome_jogador)
        self.sala_atual = self._criar_mapa()
        self.jogo_ativo = True

    def _criar_mapa(self):
        # 1. Criar as Salas
        entrada = Sala("Entrada da Caverna", "Uma entrada escura e úmida. O ar está pesado.")
        corredor = Sala("Corredor Principal", "Um corredor longo. Há uma tocha bruxuleante na parede.")
        tesouro = Sala("Sala do Tesouro", "Uma sala pequena com um baú velho no centro.")
        covil = Sala("Covil do Orc", "Um lugar fedorento com ossos espalhados.")

        # 2. Ligar as Saídas
        entrada.adicionar_saida("norte", corredor)
        corredor.adicionar_saida("sul", entrada)
        corredor.adicionar_saida("leste", tesouro)
        corredor.adicionar_saida("oeste", covil)
        tesouro.adicionar_saida("oeste", corredor)
        covil.adicionar_saida("leste", corredor)

        # 3. Adicionar Itens e Monstros
        corredor.monstro = criar_goblin()
        tesouro.item_no_chao = Arma(nome="Espada Curta", dano_bonus=5)
        covil.monstro = criar_orc()
        covil.item_no_chao = PocaoDeCura() # Uma poção extra no covil

        return entrada # O jogo começa na entrada

    def iniciar_combate(self):
        monstro = self.sala_atual.monstro
        print(f"--- COMBATE INICIADO: {self.jogador.nome} vs {monstro.nome} ---")

        while self.jogador.esta_vivo() and monstro.esta_vivo():
            self.jogador.mostrar_status()
            acao = input("Ação (atacar, usar [item], fugir): ").lower().split()

            if acao[0] == "atacar":
                # *** PONTO ALTO DO POLIMORFISMO ***
                # Turno do Jogador
                self.jogador.atacar(monstro)
                
                # Turno do Monstro (se vivo)
                if monstro.esta_vivo():
                    monstro.atacar(self.jogador)
                
            elif acao[0] == "usar" and len(acao) > 1:
                nome_item = " ".join(acao[1:])
                self.jogador.usar_item(nome_item)
                # Usar item conta como um turno, monstro ataca
                if monstro.esta_vivo():
                    monstro.atacar(self.jogador)
            
            elif acao[0] == "fugir":
                print("Você foge do combate!")
                # (Num jogo real, poderia ter chance de falha)
                break
            else:
                print("Ação inválida.")
        
        # Fim do combate
        if not self.jogador.esta_vivo():
            print("Você morreu... Game Over.")
            self.jogo_ativo = False
        elif not monstro.esta_vivo():
            print(f"Você derrotou o {monstro.nome}!")
            self.sala_atual.monstro = None # Remove o monstro da sala

    def loop_principal(self):
        self.sala_atual.descrever()

        # Verifica se há um monstro vivo na sala
        if self.sala_atual.monstro and self.sala_atual.monstro.esta_vivo():
            self.iniciar_combate()
            if not self.jogo_ativo: # Checa se o jogador morreu
                return

        # Se não houver combate (ou o combate acabou), processa comandos normais
        comando_bruto = input("\nO que você faz? (ir [direcao], pegar, usar [item], status, sair): ").lower().split()
        if not comando_bruto:
            return

        verbo = comando_bruto[0]
        
        if verbo == "ir" and len(comando_bruto) > 1:
            direcao = comando_bruto[1]
            if direcao in self.sala_atual.saidas:
                self.sala_atual = self.sala_atual.saidas[direcao]
            else:
                print(f"Você não pode ir para '{direcao}'.")
        
        elif verbo == "pegar":
            item = self.sala_atual.item_no_chao
            if item:
                if isinstance(item, Arma): # Checagem de tipo
                    self.jogador.equipar_arma(item)
                elif isinstance(item, Item):
                    self.jogador.pegar_item(item)
                self.sala_atual.item_no_chao = None
            else:
                print("Não há nada para pegar aqui.")
        
        elif verbo == "usar" and len(comando_bruto) > 1:
            nome_item = " ".join(comando_bruto[1:])
            self.jogador.usar_item(nome_item)

        elif verbo == "status":
            self.jogador.mostrar_status()

        elif verbo == "sair":
            print("Até a próxima, aventureiro!")
            self.jogo_ativo = False
        
        else:
            print("Comando desconhecido.")

    def executar(self):
        print("Bem-vindo à Caverna do Desafio!")
        while self.jogo_ativo:
            self.loop_principal()

# --- Ponto de Entrada do Programa ---
if __name__ == "__main__":
    jogo = Jogo()
    jogo.executar()