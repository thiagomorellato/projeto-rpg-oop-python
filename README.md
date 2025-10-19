# Projeto: Mini-RPG de Texto em Python (OOP)

Este é um projeto de console simples que implementa um jogo de aventura em texto (Text-Based RPG). O objetivo principal é demonstrar os 4 pilares da Programação Orientada a Objetos (OOP) em Python.

## Como Rodar

1.  Certifique-se de ter o Python 3.10+ instalado.
2.  Clone este repositório.
3.  Navegue até a pasta do projeto.
4.  Execute o arquivo principal:
    ```bash
    python main.py
    ```
5.  Siga as instruções no console.

## Conceitos de OOP Aplicados

Este projeto foi estruturado para destacar os pilares da OOP:

### 1. Abstração

* **`entidade.py`**: A classe `Entidade` é uma Classe Base Abstrata (ABC). Ela define o "contrato" de tudo o que pode viver, lutar e morrer no jogo (como `nome`, `pontos_de_vida` e `esta_vivo()`).
* **`item.py`**: A classe `Item` também é abstrata. Ela força que qualquer classe filha (como `PocaoDeCura`) implemente um método `usar(alvo)`.
* O método `atacar()` em `Entidade` é um `@abstractmethod`, forçando `Jogador` e `Monstro` a ter sua própria lógica de ataque.

### 2. Herança

* **`jogador.py`**: A classe `Jogador` herda de `Entidade`. Ela ganha automaticamente todos os atributos e métodos de `Entidade` (como `receber_dano()` e `curar()`).
* **`monstro.py`**: A classe `Monstro` também herda de `Entidade`.
* **`item.py`**: A classe `PocaoDeCura` herda de `Item`, implementando seu método `usar()`.

### 3. Encapsulamento

* Em `entidade.py`, os atributos `_pontos_de_vida` e `_forca` são prefixados com `_`. Isso é uma convenção em Python para indicar que eles não devem ser acessados diretamente.
* Para ler os pontos de vida, usamos uma `@property` (um "getter").
* Para modificar os pontos de vida, usamos métodos públicos como `receber_dano(dano)` e `curar(quantidade)`. Isso protege o estado interno da entidade (ex: impede que a vida fique negativa ou ultrapasse o máximo).

### 4. Polimorfismo

O polimorfismo ("muitas formas") é demonstrado de duas maneiras principais:

1.  **Polimorfismo de Combate (em `main.py`)**:
    * No loop de combate (`iniciar_combate`), o código chama `jogador.atacar(monstro)` e `monstro.atacar(jogador)`.
    * Ambos são `Entidade`, mas o Python executa a versão *correta* do método `atacar` para cada um:
        * O `atacar` do `Jogador` considera a `arma_equipada`.
        * O `atacar` do `Monstro` usa apenas sua `_forca` base.

2.  **Polimorfismo de Itens (em `jogador.py`)**:
    * O inventário do jogador é uma `list[Item]`.
    * Quando o jogador decide `usar_item()`, o código simplesmente encontra o `item` na lista e chama `item.usar(self)`.
    * O sistema não precisa saber *qual* item está sendo usado. Ele apenas confia que o objeto (seja `PocaoDeCura` ou outro item futuro) saberá como se "usar".