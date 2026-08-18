import random  # Importa o módulo random, usado para gerar números e escolhas aleatórias


# ============================================================
# FUNÇÃO PARA MOSTRAR O TÍTULO
# ============================================================

def mostrar_titulo():  # Define uma função chamada mostrar_titulo

    # Cria uma string multilinha contendo a arte do título
    # O r antes das aspas impede que o Python interprete as barras invertidas
    title = r"""
                    ==                     ==
                 <^\()/^>               <^\()/^>
                  \/  \/                 \/  \/
                   /__\      .  '  .      /__\
      ==            /\    .     |     .    /\            ==
   <^\()/^>       !_\/       '  |  '       \/_!       <^\()/^>
    \/  \/     !_/I_||  .  '   \'/   '  .  ||_I\_!     \/  \/
     /__\     /I_/| ||      -== + ==-      || |\_I\     /__\
     /_ \   !//|  | ||  '  .   /.\   .  '  || |  |\\!   /_ \
    (-   ) /I/ |  | ||       .  |  .       || |  | \I\ (=   )
     \__/!//|  |  | ||    '     |     '    || |  |  |\\!\__/
     /  \I/ |  |  | ||       '  .  '    *  || |  |  | \I/  \
    {_ __}  |  |  | ||                     || |  |  |  {____}
 _!__|= ||  |  |  | ||   *      +          || |  |  |  ||  |__!_
 _I__|  ||__|__|__|_||          A          ||_|__|__|__||- |__I_
 -|--|- ||--|--|--|-||       __/_\__  *    ||-|--|--|--||= |--|-
  |  |  ||  |  |  | ||      /\-'o'-/\      || |  |  |  ||  |  |
  |  |= ||  |  |  | ||     _||:<_>:||_     || |  |  |  ||= |  |
  |  |- ||  |  |  | || *  /\_/=====\_/\  * || |  |  |  ||= |  |
  |  |- ||  |  |  | ||  __|:_:_[I]_:_:|__  || |  |  |  ||- |  |
 _|__|  ||__|__|__|_||:::::::::::::::::::::||_|__|__|__||  |__|_
 -|--|= ||--|--|--|-||:::::::::::::::::::::||-|--|--|--||- |--|-
  jgs|- ||  |  |  | ||:::::::::::::::::::::|| |  |  |  ||= |  |
~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^~~~~~~~~~
    """

    print(title)  # Mostra a arte do título na tela

    # Mostra o nome do jogo
    print("             ANTI-MATTER RPG")

    # Mostra uma linha para organizar a interface
    print("============================================================")


# ============================================================
# FUNÇÃO PARA INICIAR UM NOVO JOGO
# ============================================================

def iniciar_novo_jogo():  # Cria a função que cria os atributos iniciais do jogador

    # Pede ao jogador para digitar o nome
    nome = input("Qual o seu nome? ")

    # Define o HP atual inicial do jogador
    hp = 100

    # Define o HP máximo inicial do jogador
    hp_max = 100

    # Define o nível inicial
    lv = 1

    # Define a força inicial
    forca = 10

    # Define a defesa inicial
    defesa = 3

    # Define a quantidade inicial de experiência
    exp = 0

    # Define a quantidade inicial de dinheiro
    ouro = 0

    # Cria uma lista vazia para armazenar os itens
    inventario = []

    # Define a arma inicial do jogador
    arma = "Punhos"

    # Define a defesa inicial do jogador
    armadura = "Roupa comum"

    # Define que o jogador está vivo
    status = True

    # Retorna todas as informações criadas
    return (
        nome,
        hp,
        hp_max,
        lv,
        forca,
        defesa,
        exp,
        ouro,
        inventario,
        arma,
        armadura,
        status
    )


# ============================================================
# FUNÇÃO PARA SORTEAR UM INIMIGO
# ============================================================

def sortear_monstro(jogador_lv):  # Recebe o nível do jogador para definir os inimigos

    # Cria uma lista com todos os inimigos disponíveis
    # Cada inimigo possui:
    # [nome, hp, força, defesa, experiência]
    inimigos = [

        ["Rato Sombrio", 25, 5, 1, 12],  # Inimigo fraco
        ["Goblin Saqueador", 40, 7, 2, 20],  # Inimigo básico
        ["Lobo das Trevas", 55, 9, 3, 30],  # Inimigo intermediário
        ["Orc Guerreiro", 85, 13, 5, 45],  # Inimigo mais forte
        ["Cavaleiro Corrompido", 120, 17, 7, 65],  # Inimigo avançado
        ["Múmia Ancestral", 160, 20, 9, 85],  # Inimigo forte
        ["Quimera", 220, 26, 12, 120],  # Inimigo muito forte
        ["Demônio Abissal", 300, 32, 15, 180],  # Inimigo de alto nível
        ["Dragão Antigo", 500, 42, 20, 300]  # Um dos inimigos mais fortes
    ]

    # Calcula quantos inimigos podem aparecer
    # O jogador começa enfrentando os primeiros inimigos da lista
    limite = min(len(inimigos), 2 + jogador_lv // 2)

    # Escolhe aleatoriamente um inimigo entre os disponíveis
    inimigo = random.choice(inimigos[:limite])

    # Pega o nome do inimigo
    nome = inimigo[0]

    # Pega o HP base do inimigo
    hp_base = inimigo[1]

    # Pega a força base do inimigo
    forca_base = inimigo[2]

    # Pega a defesa base do inimigo
    defesa_base = inimigo[3]

    # Pega a experiência que o inimigo concede
    exp_base = inimigo[4]

    # Define uma escala para os inimigos ficarem mais fortes
    # conforme o jogador sobe de nível
    escala = 1 + (jogador_lv - 1) * 0.12

    # Calcula o HP final do inimigo
    hp = int(hp_base * escala)

    # Calcula a força final do inimigo
    forca = int(forca_base * escala)

    # Calcula a defesa final do inimigo
    defesa = int(defesa_base * escala)

    # Calcula a experiência final recebida
    exp = int(exp_base * escala)

    # Retorna todas as informações do inimigo
    return [nome, hp, forca, defesa, exp]


# ============================================================
# FUNÇÃO DE ATAQUE
# ============================================================

def ataque(
    atacante_nome,       # Nome de quem está atacando
    atacante_forca,      # Força de quem está atacando
    defensor_nome,       # Nome de quem está defendendo
    defensor_hp,         # HP atual do defensor
    defensor_defesa      # Defesa do defensor
):

    # Sorteia um número de 1 a 20
    # Esse número determina se o ataque erra, acerta ou é crítico
    sorte = random.randint(1, 20)

    # Se o número sorteado for 1 ou 2, o ataque erra
    if sorte <= 2:

        # Mostra que o ataque falhou
        print(f"\n{atacante_nome} errou o ataque!")

        # Retorna o HP sem alterações
        # True significa que o defensor continua vivo
        return defensor_hp, True

    # Define se o ataque será crítico
    # 19 e 20 são resultados críticos
    critico = sorte >= 19

    # Calcula o dano inicial
    # A força é somada com um valor aleatório entre -3 e +5
    dano = atacante_forca + random.randint(-3, 5)

    # A defesa do inimigo reduz o dano
    dano -= defensor_defesa

    # Verifica se o ataque foi crítico
    if critico:

        # Multiplica o dano crítico por 1.8
        dano = int(dano * 1.8)

        # Mostra a mensagem de ataque crítico
        print(
            f"\nACERTO CRITICO! "
            f"{atacante_nome} acertou {defensor_nome}!"
        )

    else:

        # Mostra uma mensagem normal de ataque
        print(
            f"\n{atacante_nome} acertou "
            f"{defensor_nome}!"
        )

    # Garante que o dano nunca seja menor que 1
    if dano < 1:

        # Define o dano mínimo como 1
        dano = 1

    # Retira o dano do HP do defensor
    defensor_hp -= dano

    # Mostra a quantidade de dano causada
    print(f"{defensor_nome} sofreu {dano} de dano!")

    # Verifica se o HP do defensor chegou a zero
    if defensor_hp <= 0:

        # Mostra que o defensor morreu
        print(f"{defensor_nome} foi derrotado!")

        # Retorna HP zero e False
        # False significa que o defensor morreu
        return 0, False

    # Se o HP ainda for maior que zero
    # retorna o HP atualizado e True
    return defensor_hp, True


# ============================================================
# FUNÇÃO DE LEVEL UP
# ============================================================

def calcular_level(
    jogador_lv,        # Nível atual
    jogador_exp,       # Experiência atual
    jogador_hp,        # HP atual
    jogador_hp_max,    # HP máximo atual
    jogador_forca,     # Força atual
    jogador_defesa     # Defesa atual
):

    # Continua verificando level up enquanto houver XP suficiente
    while jogador_exp >= 50 * jogador_lv:

        # Retira do XP a quantidade necessária para subir de nível
        jogador_exp -= 50 * jogador_lv

        # Aumenta o nível em 1
        jogador_lv += 1

        # Aumenta o HP máximo em 15
        jogador_hp_max += 15

        # Recupera todo o HP
        jogador_hp = jogador_hp_max

        # Aumenta a força em 4
        jogador_forca += 4

        # Aumenta a defesa em 2
        jogador_defesa += 2

        # Mostra as informações do level up
        print("\n================================")
        print("             LEVEL UP")
        print("================================")

        # Mostra o novo nível
        print(f"Você alcançou o nível {jogador_lv}!")

        # Mostra o novo HP máximo
        print(f"HP máximo: {jogador_hp_max}")

        # Mostra a nova força
        print(f"Força: {jogador_forca}")

        # Mostra a nova defesa
        print(f"Defesa: {jogador_defesa}")

    # Retorna todos os valores atualizados
    return (
        jogador_lv,
        jogador_exp,
        jogador_hp,
        jogador_hp_max,
        jogador_forca,
        jogador_defesa
    )


# ============================================================
# FUNÇÃO PARA SORTEAR ITENS
# ============================================================

def obter_item():  # Cria uma função que sorteia um item

    # Gera um número aleatório entre 1 e 100
    chance = random.randint(1, 100)

    # Os primeiros 30% dão Poção Pequena
    if chance <= 30:

        # Define o item sorteado
        item = "Poção Pequena"

    # De 31 até 45 dão Poção Média
    elif chance <= 45:

        # Define o item sorteado
        item = "Poção Média"

    # De 46 até 55 dão Poção Grande
    elif chance <= 55:

        # Define o item sorteado
        item = "Poção Grande"

    # De 56 até 65 dão Elixir
    elif chance <= 65:

        # Define o item sorteado
        item = "Elixir"

    # De 66 até 73 dão Bomba
    elif chance <= 73:

        # Define o item sorteado
        item = "Bomba"

    # De 74 até 80 dão Pedra de Força
    elif chance <= 80:

        # Define o item sorteado
        item = "Pedra de Força"

    # De 81 até 87 dão Pedra de Defesa
    elif chance <= 87:

        # Define o item sorteado
        item = "Pedra de Defesa"

    # De 88 até 92 dão Pergaminho de Cura
    elif chance <= 92:

        # Define o item sorteado
        item = "Pergaminho de Cura"

    # De 93 até 97 dão Poção Suprema
    elif chance <= 97:

        # Define o item sorteado
        item = "Poção Suprema"

    # Os últimos 3% dão a relíquia
    else:

        # Define o item raro
        item = "Relíquia Misteriosa"

    # Mostra o item encontrado
    print(f"\nVocê encontrou: {item}!")

    # Retorna o nome do item
    return item


# ============================================================
# FUNÇÃO DE RECOMPENSAS
# ============================================================

def coletar_recompensas(inventario):  # Recebe o inventário do jogador

    # Sorteia um número de 1 a 100
    chance = random.randint(1, 100)

    # Existe 65% de chance de ganhar item
    if chance <= 65:

        # Escolhe a quantidade de itens
        # 1 item é muito mais comum que 2 ou 3
        quantidade = random.choices(
            [1, 2, 3],
            weights=[70, 25, 5]
        )[0]

        # Mostra que foram encontradas recompensas
        print("\nRECOMPENSAS:")

        # Repete de acordo com a quantidade sorteada
        for _ in range(quantidade):

            # Sorteia um item
            item = obter_item()

            # Coloca o item no inventário
            inventario.append(item)

    else:

        # Caso a chance não seja suficiente
        print("\nVocê não encontrou nenhum item.")


# ============================================================
# FUNÇÃO DA LOJA
# ============================================================

def loja(
    ouro,          # Quantidade atual de ouro
    inventario,    # Lista de itens
    forca,         # Força atual
    defesa,        # Defesa atual
    arma,          # Arma atualmente equipada
    armadura       # Armadura atualmente equipada
):

    # Mantém a loja aberta até o jogador escolher sair
    while True:

        # Mostra o título da loja
        print("\n================================")
        print("             LOJA")
        print("================================")

        # Mostra o dinheiro disponível
        print(f"Ouro: {ouro}")

        # Mostra as categorias
        print("\n1. Equipamentos")
        print("2. Pocoes")
        print("3. Boosts")
        print("4. Sair")

        # Tenta receber uma opção numérica
        try:

            # Converte o texto digitado para inteiro
            opcao = int(input("\nEscolha: "))

        # Caso o jogador digite letras
        except ValueError:

            # Mostra mensagem de erro
            print("Digite um número válido!")

            # Volta para o começo da loja
            continue

        # ====================================================
        # CATEGORIA DE EQUIPAMENTOS
        # ====================================================

        if opcao == 1:

            # Mostra o título dos equipamentos
            print("\n========== EQUIPAMENTOS ==========")

            # Mostra as armas disponíveis
            print("1. Espada de Ferro")
            print("   +5 Força | 100 moedas")

            print("\n2. Espada de Aço")
            print("   +10 Força | 250 moedas")

            print("\n3. Espada Flamejante")
            print("   +18 Força | 500 moedas")

            print("\n4. Lamina Lendaria")
            print("   +30 Força | 1000 moedas")

            # Mostra as armaduras disponíveis
            print("\n5. Armadura de Couro")
            print("   +5 Defesa | 120 moedas")

            print("\n6. Armadura de Ferro")
            print("   +10 Defesa | 300 moedas")

            print("\n7. Armadura Negra")
            print("   +18 Defesa | 600 moedas")

            # Opção para voltar
            print("\n8. Cancelar")

            # Tenta receber a compra
            try:

                # Converte a opção para número
                compra = int(input("\nEscolha: "))

            except ValueError:

                # Mostra erro caso não seja número
                print("Opcao invalida!")

                # Volta ao menu da loja
                continue

            # ====================================================
            # ESPADA DE FERRO
            # ====================================================

            if compra == 1:

                # Verifica se o jogador tem pelo menos 100 moedas
                if ouro >= 100:

                    # Retira 100 moedas
                    ouro -= 100

                    # Verifica se já possui uma arma equipada
                    if arma == "Punhos":

                        # Como os punhos não dão bônus, adicionamos os 5
                        forca += 5

                    else:

                        # Remove o bônus da arma anterior
                        # Isso evita acumular equipamentos
                        forca -= bonus_arma(arma)

                        # Adiciona o bônus da nova arma
                        forca += 5

                    # Define a nova arma equipada
                    arma = "Espada de Ferro"

                    # Mostra a compra
                    print("Você equipou a Espada de Ferro.")

                else:

                    # Mostra que o jogador não possui dinheiro suficiente
                    print("Você não tem ouro suficiente.")

            # ====================================================
            # ESPADA DE AÇO
            # ====================================================

            elif compra == 2:

                # Verifica se possui dinheiro suficiente
                if ouro >= 250:

                    # Retira o preço
                    ouro -= 250

                    # Remove o bônus da arma anterior
                    forca -= bonus_arma(arma)

                    # Adiciona o bônus da Espada de Aço
                    forca += 10

                    # Atualiza a arma equipada
                    arma = "Espada de Aço"

                    # Mostra a mensagem
                    print("Você equipou a Espada de Aço.")

                else:

                    # Informa falta de dinheiro
                    print("Você não tem ouro suficiente.")

            # ====================================================
            # ESPADA FLAMEJANTE
            # ====================================================

            elif compra == 3:

                # Verifica o dinheiro
                if ouro >= 500:

                    # Retira o preço
                    ouro -= 500

                    # Remove o bônus da arma anterior
                    forca -= bonus_arma(arma)

                    # Adiciona o bônus da nova arma
                    forca += 18

                    # Define a nova arma
                    arma = "Espada Flamejante"

                    # Mostra a mensagem
                    print("Você equipou a Espada Flamejante.")

                else:

                    # Informa que falta dinheiro
                    print("Você não tem ouro suficiente.")

            # ====================================================
            # LÂMINA LENDÁRIA
            # ====================================================

            elif compra == 4:

                # Verifica se possui dinheiro suficiente
                if ouro >= 1000:

                    # Retira o preço
                    ouro -= 1000

                    # Remove o bônus da arma antiga
                    forca -= bonus_arma(arma)

                    # Adiciona o bônus da arma lendária
                    forca += 30

                    # Atualiza o equipamento
                    arma = "Lamina Lendaria"

                    # Mostra a mensagem
                    print("Você equipou a Lamina Lendaria.")

                else:

                    # Informa que falta dinheiro
                    print("Você não tem ouro suficiente.")

            # ====================================================
            # ARMADURA DE COURO
            # ====================================================

            elif compra == 5:

                # Verifica se possui dinheiro suficiente
                if ouro >= 120:

                    # Retira o preço
                    ouro -= 120

                    # Remove o bônus da armadura antiga
                    defesa -= bonus_armadura(armadura)

                    # Adiciona o bônus da nova armadura
                    defesa += 5

                    # Define a nova armadura
                    armadura = "Armadura de Couro"

                    # Mostra a mensagem
                    print("Você equipou a Armadura de Couro.")

                else:

                    # Informa que falta dinheiro
                    print("Você não tem ouro suficiente.")

            # ====================================================
            # ARMADURA DE FERRO
            # ====================================================

            elif compra == 6:

                # Verifica se possui dinheiro suficiente
                if ouro >= 300:

                    # Retira o preço
                    ouro -= 300

                    # Remove a defesa da armadura antiga
                    defesa -= bonus_armadura(armadura)

                    # Adiciona a defesa da nova armadura
                    defesa += 10

                    # Atualiza a armadura
                    armadura = "Armadura de Ferro"

                    # Mostra a mensagem
                    print("Você equipou a Armadura de Ferro.")

                else:

                    # Informa que falta dinheiro
                    print("Você não tem ouro suficiente.")

            # ====================================================
            # ARMADURA NEGRA
            # ====================================================

            elif compra == 7:

                # Verifica o dinheiro
                if ouro >= 600:

                    # Retira o preço
                    ouro -= 600

                    # Remove o bônus da armadura antiga
                    defesa -= bonus_armadura(armadura)

                    # Adiciona o bônus da nova armadura
                    defesa += 18

                    # Atualiza a armadura
                    armadura = "Armadura Negra"

                    # Mostra a mensagem
                    print("Você equipou a Armadura Negra.")

                else:

                    # Informa falta de dinheiro
                    print("Você não tem ouro suficiente.")

            # Se escolheu cancelar
            elif compra == 8:

                # Volta ao menu principal da loja
                continue

            else:

                # Informa que a opção não existe
                print("Opcao invalida.")

        # ====================================================
        # CATEGORIA DE POÇÕES
        # ====================================================

        elif opcao == 2:

            # Mostra o menu de poções
            print("\n========== POCOES ==========")

            # Mostra as opções de cura
            print("1. Pocao Pequena - 25 moedas")
            print("2. Pocao Media - 50 moedas")
            print("3. Pocao Grande - 90 moedas")
            print("4. Pocao Suprema - 200 moedas")
            print("5. Pergaminho de Cura - 150 moedas")

            # Opção para cancelar
            print("6. Cancelar")

            # Tenta receber a escolha
            try:

                # Converte para número
                compra = int(input("\nEscolha: "))

            except ValueError:

                # Mostra erro
                print("Opcao invalida!")

                # Volta para a loja
                continue

            # Dicionário contendo os itens e preços
            precos = {

                # Número da opção:
                # (nome do item, preço)
                1: ("Pocao Pequena", 25),
                2: ("Pocao Media", 50),
                3: ("Pocao Grande", 90),
                4: ("Pocao Suprema", 200),
                5: ("Pergaminho de Cura", 150)
            }

            # Verifica se a opção existe no dicionário
            if compra in precos:

                # Pega o nome e o preço do item
                item, preco = precos[compra]

                # Verifica se o jogador possui dinheiro
                if ouro >= preco:

                    # Retira o preço do ouro
                    ouro -= preco

                    # Adiciona o item ao inventário
                    inventario.append(item)

                    # Mostra a confirmação
                    print(f"Você comprou: {item}.")

                else:

                    # Mostra que falta dinheiro
                    print("Você não tem ouro suficiente.")

        # ====================================================
        # CATEGORIA DE BOOSTS
        # ====================================================

        elif opcao == 3:

            # Mostra o menu de boosts
            print("\n========== BOOSTS ==========")

            # Mostra os boosts disponíveis
            print("1. Pocao de Forca +5 - 100 moedas")
            print("2. Pocao de Forca +10 - 250 moedas")
            print("3. Pocao de Defesa +5 - 100 moedas")
            print("4. Pocao de Defesa +10 - 250 moedas")

            # Opção para cancelar
            print("5. Cancelar")

            # Tenta receber a escolha
            try:

                # Converte o texto para número
                compra = int(input("\nEscolha: "))

            except ValueError:

                # Mostra erro
                print("Opcao invalida!")

                # Volta para a loja
                continue

            # Dicionário contendo os boosts
            boosts = {

                # Número da opção:
                # (nome do item, preço)
                1: ("Pocao de Forca +5", 100),
                2: ("Pocao de Forca +10", 250),
                3: ("Pocao de Defesa +5", 100),
                4: ("Pocao de Defesa +10", 250)
            }

            # Verifica se a opção escolhida existe
            if compra in boosts:

                # Obtém o nome e o preço
                item, preco = boosts[compra]

                # Verifica o dinheiro
                if ouro >= preco:

                    # Retira o dinheiro
                    ouro -= preco

                    # Coloca a poção no inventário
                    inventario.append(item)

                    # Mostra a confirmação
                    print(f"Você comprou: {item}.")

                else:

                    # Informa que falta dinheiro
                    print("Você não tem ouro suficiente.")

        # ====================================================
        # SAIR DA LOJA
        # ====================================================

        elif opcao == 4:

            # Mostra uma mensagem
            print("Você saiu da loja.")

            # Encerra o loop da loja
            break

        else:

            # Informa que a opção não existe
            print("Opcao invalida.")

    # Retorna os valores que podem ter sido alterados
    return (
        ouro,
        inventario,
        forca,
        defesa,
        arma,
        armadura
    )


# ============================================================
# FUNÇÃO PARA CALCULAR BÔNUS DA ARMA
# ============================================================

def bonus_arma(arma):  # Recebe o nome da arma atualmente equipada

    # Verifica qual arma está equipada
    if arma == "Punhos":

        # Punhos não possuem bônus
        return 0

    elif arma == "Espada de Ferro":

        # Espada de Ferro dá +5
        return 5

    elif arma == "Espada de Aço":

        # Espada de Aço dá +10
        return 10

    elif arma == "Espada Flamejante":

        # Espada Flamejante dá +18
        return 18

    elif arma == "Lamina Lendaria":

        # Lâmina lendária dá +30
        return 30

    # Caso a arma não seja reconhecida
    return 0


# ============================================================
# FUNÇÃO PARA CALCULAR BÔNUS DA ARMADURA
# ============================================================

def bonus_armadura(armadura):  # Recebe o nome da armadura

    # Verifica se é a roupa inicial
    if armadura == "Roupa comum":

        # Roupa comum não possui defesa adicional
        return 0

    elif armadura == "Armadura de Couro":

        # Armadura de couro dá +5 defesa
        return 5

    elif armadura == "Armadura de Ferro":

        # Armadura de ferro dá +10 defesa
        return 10

    elif armadura == "Armadura Negra":

        # Armadura negra dá +18 defesa
        return 18

    # Caso não encontre a armadura
    return 0


# ============================================================
# FUNÇÃO PARA USAR ITENS
# ============================================================

def usar_item(
    inventario,       # Inventário atual
    jogador_hp,       # HP atual
    jogador_hp_max,   # HP máximo
    jogador_forca,    # Força atual
    jogador_defesa    # Defesa atual
):

    # Verifica se o inventário está vazio
    if not inventario:

        # Mostra a mensagem
        print("\nSeu inventario esta vazio.")

        # Retorna os valores sem modificações
        return (
            jogador_hp,
            inventario,
            jogador_forca,
            jogador_defesa
        )

    # Mostra o título do inventário
    print("\n========== INVENTARIO ==========")

    # enumerate fornece o número e o item
    for i, item in enumerate(inventario):

        # Mostra o item começando pelo número 1
        print(f"{i + 1}. {item}")

    # Permite cancelar
    print("0. Cancelar")

    # Tenta receber uma opção
    try:

        # Converte a opção para inteiro
        opcao = int(input("\nEscolha um item: "))

    except ValueError:

        # Mostra erro
        print("Opcao invalida.")

        # Retorna os valores atuais
        return (
            jogador_hp,
            inventario,
            jogador_forca,
            jogador_defesa
        )

    # Se escolheu 0, cancela
    if opcao == 0:

        # Retorna sem alterar nada
        return (
            jogador_hp,
            inventario,
            jogador_forca,
            jogador_defesa
        )

    # Verifica se o índice escolhido existe
    if opcao < 1 or opcao > len(inventario):

        # Mostra erro
        print("Item invalido.")

        # Retorna os valores atuais
        return (
            jogador_hp,
            inventario,
            jogador_forca,
            jogador_defesa
        )

    # Pega o item escolhido
    # opcao - 1 transforma o número mostrado ao jogador
    # no índice usado pelo Python
    item = inventario.pop(opcao - 1)

    # ========================================================
    # POÇÃO PEQUENA
    # ========================================================

    if item == "Pocao Pequena":

        # Recupera 25 HP
        jogador_hp = min(
            jogador_hp + 25,
            jogador_hp_max
        )

        # Mostra o resultado
        print("Você recuperou 25 HP.")

    # ========================================================
    # POÇÃO MÉDIA
    # ========================================================

    elif item == "Pocao Media":

        # Recupera 50 HP
        jogador_hp = min(
            jogador_hp + 50,
            jogador_hp_max
        )

        # Mostra o resultado
        print("Você recuperou 50 HP.")

    # ========================================================
    # POÇÃO GRANDE
    # ========================================================

    elif item == "Pocao Grande":

        # Recupera 75 HP
        jogador_hp = min(
            jogador_hp + 75,
            jogador_hp_max
        )

        # Mostra o resultado
        print("Você recuperou 75 HP.")

    # ========================================================
    # POÇÃO SUPREMA
    # ========================================================

    elif item == "Pocao Suprema":

        # Recupera todo o HP
        jogador_hp = jogador_hp_max

        # Mostra o resultado
        print("Seu HP foi completamente restaurado.")

    # ========================================================
    # PERGAMINHO
    # ========================================================

    elif item == "Pergaminho de Cura":

        # Recupera todo o HP
        jogador_hp = jogador_hp_max

        # Mostra o resultado
        print("O pergaminho restaurou todo seu HP.")

    # ========================================================
    # BOOST DE FORÇA +5
    # ========================================================

    elif item == "Pocao de Forca +5":

        # Aumenta permanentemente a força
        jogador_forca += 5

        # Mostra o resultado
        print("Sua força aumentou permanentemente em 5.")

    # ========================================================
    # BOOST DE FORÇA +10
    # ========================================================

    elif item == "Pocao de Forca +10":

        # Aumenta permanentemente a força
        jogador_forca += 10

        # Mostra o resultado
        print("Sua força aumentou permanentemente em 10.")

    # ========================================================
    # BOOST DE DEFESA +5
    # ========================================================

    elif item == "Pocao de Defesa +5":

        # Aumenta permanentemente a defesa
        jogador_defesa += 5

        # Mostra o resultado
        print("Sua defesa aumentou permanentemente em 5.")

    # ========================================================
    # BOOST DE DEFESA +10
    # ========================================================

    elif item == "Pocao de Defesa +10":

        # Aumenta permanentemente a defesa
        jogador_defesa += 10

        # Mostra o resultado
        print("Sua defesa aumentou permanentemente em 10.")

    # ========================================================
    # ELIXIR
    # ========================================================

    elif item == "Elixir":

        # Recupera 40 HP
        jogador_hp = min(
            jogador_hp + 40,
            jogador_hp_max
        )

        # Aumenta a força em 2
        jogador_forca += 2

        # Mostra o resultado
        print("Você recuperou HP e ganhou 2 de força.")

    # ========================================================
    # PEDRA DE FORÇA
    # ========================================================

    elif item == "Pedra de Força":

        # Aumenta a força em 5
        jogador_forca += 5

        # Mostra o resultado
        print("Sua força aumentou permanentemente em 5.")

    # ========================================================
    # PEDRA DE DEFESA
    # ========================================================

    elif item == "Pedra de Defesa":

        # Aumenta a defesa em 3
        jogador_defesa += 3

        # Mostra o resultado
        print("Sua defesa aumentou permanentemente em 3.")

    # ========================================================
    # RELÍQUIA
    # ========================================================

    elif item == "Relíquia Misteriosa":

        # Escolhe aleatoriamente um dos três efeitos
        efeito = random.choice([
            "forca",
            "defesa",
            "hp"
        ])

        # Verifica se o efeito sorteado foi força
        if efeito == "forca":

            # Aumenta a força
            jogador_forca += 10

            # Mostra o resultado
            print("A relíquia aumentou sua força em 10.")

        # Verifica se o efeito foi defesa
        elif efeito == "defesa":

            # Aumenta a defesa
            jogador_defesa += 6

            # Mostra o resultado
            print("A relíquia aumentou sua defesa em 6.")

        # Se não foi força nem defesa, será HP
        else:

            # Aumenta o HP máximo
            jogador_hp_max += 30

            # Recupera o HP para o novo máximo
            jogador_hp = jogador_hp_max

            # Mostra o resultado
            print("Seu HP máximo aumentou em 30.")

    # ========================================================
    # BOMBA
    # ========================================================

    elif item == "Bomba":

        # A bomba ainda não possui uma mecânica de combate
        print("A bomba foi usada, mas ainda não possui efeito.")

    # Mostra o HP atual
    print(f"HP: {jogador_hp}/{jogador_hp_max}")

    # Retorna todos os atributos modificados
    return (
        jogador_hp,
        inventario,
        jogador_forca,
        jogador_defesa
    )


# ============================================================
# FUNÇÃO PARA FUGIR
# ============================================================

def fugir(jogador_nome, jogador_lv):

    # Sorteia um número entre 1 e 100
    chance = random.randint(1, 100)

    # Define a chance de fuga
    # Quanto maior o nível, maior a chance
    chance_fuga = min(85, 50 + jogador_lv * 3)

    # Verifica se o número sorteado está dentro da chance
    if chance <= chance_fuga:

        # Mostra que conseguiu fugir
        print(f"\n{jogador_nome} conseguiu fugir.")

        # True significa que conseguiu
        return True

    # Caso contrário, não conseguiu
    print(f"\n{jogador_nome} nao conseguiu escapar.")

    # False significa que falhou
    return False


# ============================================================
# FUNÇÃO PARA MOSTRAR STATUS
# ============================================================

def visualizar_status(
    nome,
    hp,
    hp_max,
    lv,
    forca,
    defesa,
    exp,
    ouro,
    inventario,
    arma,
    armadura
):

    # Mostra o título
    print("\n================================")
    print("              STATUS")
    print("================================")

    # Mostra o nome
    print(f"Nome: {nome}")

    # Mostra o HP
    print(f"HP: {hp}/{hp_max}")

    # Mostra o nível
    print(f"Level: {lv}")

    # Mostra a experiência atual
    print(f"XP: {exp}/{50 * lv}")

    # Mostra a força
    print(f"Forca: {forca}")

    # Mostra a defesa
    print(f"Defesa: {defesa}")

    # Mostra o ouro
    print(f"Ouro: {ouro}")

    # Mostra a arma equipada
    print(f"Arma: {arma}")

    # Mostra a armadura equipada
    print(f"Armadura: {armadura}")

    # Mostra o inventário
    print("\nInventario:")

    # Verifica se existem itens
    if inventario:

        # Mostra cada item
        for item in inventario:

            print(f" - {item}")

    else:

        # Caso não existam itens
        print(" - Vazio")

    # Fecha o quadro de status
    print("================================")


# ============================================================
# FUNÇÃO PARA DAR OURO
# ============================================================

def ganhar_ouro(monstro_exp):

    # Define o mínimo de ouro
    # Inimigos que dão mais XP dão mais dinheiro
    minimo = max(5, monstro_exp // 2)

    # Define o máximo de ouro
    maximo = max(10, monstro_exp)

    # Sorteia o ouro recebido
    ouro = random.randint(minimo, maximo)

    # Mostra quanto foi recebido
    print(f"Você encontrou {ouro} moedas.")

    # Retorna o ouro
    return ouro


# ============================================================
# GAME OVER
# ============================================================

def game_over():

    # Mostra o título
    print("\n================================")
    print("            GAME OVER")
    print("================================")

    # Mostra uma mensagem final
    print("Sua aventura chegou ao fim.")

    # Encerra o programa
    exit()


# ============================================================
# FUNÇÃO PRINCIPAL
# ============================================================

def main():

    # Mostra o título do jogo
    mostrar_titulo()

    # Cria o personagem
    # Cada variável recebe um valor retornado pela função
    (
        jogador_nome,
        jogador_hp,
        jogador_hp_max,
        jogador_lv,
        jogador_forca,
        jogador_defesa,
        jogador_exp,
        jogador_ouro,
        jogador_inventario,
        jogador_arma,
        jogador_armadura,
        jogador_status
    ) = iniciar_novo_jogo()

    # Define que o jogador não está enfrentando nenhum inimigo
    jogador_enfrentando_monstro = False

    # Loop principal do jogo
    # Ele continua até o jogador escolher sair ou morrer
    while True:

        # ====================================================
        # CRIAR INIMIGO
        # ====================================================

        # Se o jogador não estiver em combate
        if not jogador_enfrentando_monstro:

            # Sorteia um novo inimigo
            (
                monstro_nome,
                monstro_hp,
                monstro_forca,
                monstro_defesa,
                monstro_exp
            ) = sortear_monstro(jogador_lv)

            # Mostra o inimigo
            print("\n================================")
            print("             PERIGO")
            print("================================")

            print(f"Um {monstro_nome} apareceu.")

            print(f"HP: {monstro_hp}")
            print(f"Forca: {monstro_forca}")
            print(f"Defesa: {monstro_defesa}")

            # Define que agora existe um combate
            jogador_enfrentando_monstro = True

        # ====================================================
        # MENU DO COMBATE
        # ====================================================

        print("\n--------------------------------")

        # Mostra o HP do jogador
        print(
            f"{jogador_nome}: "
            f"{jogador_hp}/{jogador_hp_max} HP"
        )

        # Mostra o HP do inimigo
        print(
            f"{monstro_nome}: "
            f"{monstro_hp} HP"
        )

        print("--------------------------------")

        # Mostra as opções
        print("1. Atacar")
        print("2. Usar item")
        print("3. Fugir")
        print("4. Status")
        print("5. Loja")
        print("6. Sair")

        # Tenta receber uma opção
        try:

            # Converte a entrada para inteiro
            opcao = int(input("\nEscolha: "))

        except ValueError:

            # Caso o jogador digite algo que não seja número
            print("Digite um numero valido.")

            # Volta para o começo do loop
            continue

        # ====================================================
        # OPÇÃO 1 - ATAQUE
        # ====================================================

        if opcao == 1:

            # O jogador ataca o inimigo
            monstro_hp, monstro_vivo = ataque(
                jogador_nome,
                jogador_forca,
                monstro_nome,
                monstro_hp,
                monstro_defesa
            )

            # Verifica se o inimigo morreu
            if not monstro_vivo:

                # Mostra a vitória
                print(
                    f"\nVoce derrotou {monstro_nome}!"
                )

                # Adiciona a XP do inimigo ao jogador
                jogador_exp += monstro_exp

                # Mostra a XP recebida
                print(
                    f"Voce ganhou {monstro_exp} XP."
                )

                # Gera o ouro recebido
                jogador_ouro += ganhar_ouro(
                    monstro_exp
                )

                # Tenta encontrar itens
                coletar_recompensas(
                    jogador_inventario
                )

                # Verifica se o jogador subiu de nível
                (
                    jogador_lv,
                    jogador_exp,
                    jogador_hp,
                    jogador_hp_max,
                    jogador_forca,
                    jogador_defesa
                ) = calcular_level(
                    jogador_lv,
                    jogador_exp,
                    jogador_hp,
                    jogador_hp_max,
                    jogador_forca,
                    jogador_defesa
                )

                # Informa que o combate terminou
                jogador_enfrentando_monstro = False

                # Volta para o início do loop
                continue

            # Se o inimigo não morreu,
            # ele realiza um contra-ataque
            jogador_hp, jogador_vivo = ataque(
                monstro_nome,
                monstro_forca,
                jogador_nome,
                jogador_hp,
                jogador_defesa
            )

            # Verifica se o jogador morreu
            if not jogador_vivo:

                # Encerra o jogo
                game_over()

        # ====================================================
        # OPÇÃO 2 - USAR ITEM
        # ====================================================

        elif opcao == 2:

            # Chama a função responsável pelo inventário
            (
                jogador_hp,
                jogador_inventario,
                jogador_forca,
                jogador_defesa
            ) = usar_item(
                jogador_inventario,
                jogador_hp,
                jogador_hp_max,
                jogador_forca,
                jogador_defesa
            )

        # ====================================================
        # OPÇÃO 3 - FUGIR
        # ====================================================

        elif opcao == 3:

            # Tenta fugir
            conseguiu = fugir(
                jogador_nome,
                jogador_lv
            )

            # Se conseguiu fugir
            if conseguiu:

                # Finaliza o combate atual
                jogador_enfrentando_monstro = False

            # Se não conseguiu
            else:

                # O inimigo ataca
                jogador_hp, jogador_vivo = ataque(
                    monstro_nome,
                    monstro_forca,
                    jogador_nome,
                    jogador_hp,
                    jogador_defesa
                )

                # Verifica se morreu
                if not jogador_vivo:

                    # Encerra o jogo
                    game_over()

        # ====================================================
        # OPÇÃO 4 - STATUS
        # ====================================================

        elif opcao == 4:

            # Mostra todas as informações do personagem
            visualizar_status(
                jogador_nome,
                jogador_hp,
                jogador_hp_max,
                jogador_lv,
                jogador_forca,
                jogador_defesa,
                jogador_exp,
                jogador_ouro,
                jogador_inventario,
                jogador_arma,
                jogador_armadura
            )

        # ====================================================
        # OPÇÃO 5 - LOJA
        # ====================================================

        elif opcao == 5:

            # Abre a loja
            # A loja pode alterar ouro, inventário,
            # força, defesa, arma e armadura
            (
                jogador_ouro,
                jogador_inventario,
                jogador_forca,
                jogador_defesa,
                jogador_arma,
                jogador_armadura
            ) = loja(
                jogador_ouro,
                jogador_inventario,
                jogador_forca,
                jogador_defesa,
                jogador_arma,
                jogador_armadura
            )

        # ====================================================
        # OPÇÃO 6 - SAIR
        # ====================================================

        elif opcao == 6:

            # Mostra mensagem de saída
            print("\nObrigado por jogar Anti-Matter RPG.")

            # Encerra o loop principal
            break

        # ====================================================
        # OPÇÃO INVÁLIDA
        # ====================================================

        else:

            # Informa que a opção não existe
            print("\nOpcao invalida.")


# ============================================================
# INÍCIO DO PROGRAMA
# ============================================================

if __name__ == "__main__":

    # Chama a função principal
    # É aqui que o jogo efetivamente começa
    main()