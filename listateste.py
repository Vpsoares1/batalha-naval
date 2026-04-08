Campo1 = []
Campo2 = []
for linha in range(0,6):
    lista = []
    for coluna in range(0,6):
        lista.append(0)
    Campo1.append(lista)
for linha2 in range(0,6):
    lista2 = []
    for coluna2 in range(0,6):
        lista2.append(0)
    Campo2.append(lista2)


for linha_j in range(0,6):
    nova = []
    for coluna_j in range(0,6):
        nova.append
        Campo2.append(nova)

pontos1 = 0
pontos2 = 0



resposta = 9
while(resposta != 0):
        if(pontos2 == 0):
            print(f"\n Jogo encerrado, vitoria do jogador 1")
        if(pontos1 == 0):
            print(f"\n Jogo encerrado, vitoria do jogador 2")
        print("\n Digite 1 para cadastrar navio \n Digite 2 para atacar \n Digite 3 para visualizar campo \n Digite 4 para posicionar uma armadilha \n Digite 5 para utilizar um radar \n Digite 6 para ver a pontuação \n Digite 0 para sair")
        resposta = int(input("\nDigite sua opção: "))

        if(resposta == 1):
            player =int(input("\n Qual jogador eu sou?"))
            navio = int(input("Qual tipo de navio deseja registrar? \n Digite 1 para registrar uma Fragata \n Digite 2 para registrar um Cruzador \n Digite 3 para registrar um Destroyer \n "))
            linha = int(input("\n Digite a linha:"))
            coluna = int(input("\n Digite a coluna:"))
            if(player == 1 and navio == 1):
                Campo1[linha][coluna] = 1
                pontos1 = pontos1 + 1
                print(f"\n Você possui {pontos1} pontos")
            elif(player == 2 and navio == 1):
                Campo2[linha][coluna] = 1
                pontos2 = pontos2 + 1
                print(f"\n Você possui {pontos2} pontos")

            if(player == 1 and navio == 3):
                linha_f = int(input("\n Digite a segunda linha:"))
                coluna_f = int(input("\n Digite a segunda coluna:"))
                linha_c = int(input("\n Digite a terceira linha:"))
                coluna_c = int(input("\n Digite a tereceira coluna:"))
                Campo1[linha][coluna] = 2
                Campo1[linha_f][coluna_f] = 2
                Campo1[linha_c][coluna_c] = 2
                pontos1 = pontos1 + 3
                print(f"\n Você possui {pontos1} pontos")
            elif(player == 2 and navio == 3):
                linha_f2 = int(input("\n Digite a segunda linha:"))
                coluna_f2 = int(input("\n Digite a segunda coluna:"))
                linha_c2 = int(input("\n Digite a terceira linha:"))
                coluna_c2 = int(input("\n Digite a tereceira coluna:"))
                Campo2[linha][coluna] = 2  
                Campo2[linha_f2][coluna_f2] = 2
                Campo2[linha_c2][coluna_c2] = 2
                pontos2 = pontos2 + 3
                print(f"\n Você possui {pontos2} pontos")

            if(player == 1 and navio == 2):
                linha_3 = int(input("\n Digite a segunda linha:"))
                coluna_3 = int(input("\n Digite a segunda coluna:"))
                Campo1[linha][coluna] = 3
                Campo1[linha_3][coluna_3] = 3
                pontos1 = pontos1 + 2
                print(f"\n Você possui {pontos1} pontos")
            elif(player == 2 and navio == 2):
                linha_3b = int(input("\n Digite a segunda linha:"))
                coluna_3b = int(input("\n Digite a segunda coluna:"))
                Campo2[linha][coluna] = 3
                Campo2[linha_3b][coluna_3b] = 3
                pontos2 = pontos2 + 2
                print(f"\n Você possui {pontos2} pontos")

        elif(resposta == 2):
            player =int(input("\n Qual jogador eu sou?"))
            linha = int(input("\n Digite a linha:"))
            coluna = int(input("\n Digite a coluna:"))
            if(player == 1):
                    print(Campo2[linha][coluna])
                    if(Campo2[linha][coluna] == 4):
                        print("\nArmadilha atingida! fique uma rodada sem jogar.")
                        Campo2[linha][coluna] = 0
                    elif(Campo2[linha][coluna] == 1 or Campo2[linha][coluna] == 2 or Campo2[linha][coluna] == 3):
                        print("\n Acertou!")
                        pontos2 = pontos2 - 1
                        Campo2[linha][coluna] = 0
                    else:
                        print("\n Errou")
            else:
                print(Campo1[linha][coluna])
                if(Campo1[linha][coluna] == 4):
                    print("\nArmadilha atingida! fique uma rodada sem jogar.")
                    Campo1[linha][coluna] = 0
                elif(Campo1[linha][coluna] == 1 or Campo2[linha][coluna] == 2 or Campo2[linha][coluna] == 3):
                    print("\n Acertou!")
                    pontos1 = pontos1 - 1
                    Campo1[linha][coluna] = 0
                else:
                    print("\n Errou")

        elif(resposta == 3):
            player = int(input("\n Qual jogador eu sou (1 ou 2?)"))
            if(player == 1):
                for linha in range(0,5):
                    print(Campo1[linha])
            else:
                for linha in range(0,5):
                    print(Campo2[linha])

        elif(resposta == 4):
            player =int(input("\n Qual jogador eu sou?"))
            if(player == 1):
                linha_a = int(input("\n Digite a linha:"))
                coluna_a = int(input("\n Digite a coluna:"))
                Campo1[linha_a][coluna_a] = 4
            elif(player == 2):
                linha_a2 = int(input("\n Digite a linha:"))
                coluna_a2 = int(input("\n Digite a coluna:"))
                Campo2[linha_a2][coluna_a2] = 4

        elif(resposta == 5):
            player = int(input("\n Qual jogador eu sou (1 ou 2?)"))
            if(player == 1):
                inimigo = Campo2
                print("\n Digite 1 para ver linha \n Digite 2 para ver coluna")
                escolha = int(input("\n Digite sua escolha:"))
                if(escolha == 1):
                    linha = int(input("\n Qual linha você deseja ver?"))
                    if any(valor in [1, 2, 3] for valor in inimigo[linha]):
                        print("Radar detectou navio na linha!")
                    else:
                        print("Nenhum navio na linha.")
                elif(escolha == 2):
                    coluna = int(input("\n Qual coluna você deseja ver?"))
                    if any(valor in [1, 2, 3] for valor in inimigo[coluna]):
                        print("Radar detectou navio na coluna!")
                    else:
                        print("Nenhum navio na coluna.")
            if(player == 2):
                inimigo = Campo1
                print("\n Digite 1 para ver linha \n Digite 2 para ver coluna")
                escolha = int(input("\n Digite sua escolha:"))
                if(escolha == 1):
                    linha = int(input("\n Qual linha você deseja ver?"))
                    if any(valor in [1, 2, 3] for valor in inimigo[linha]):
                        print("Radar detectou navio na linha!")
                    else:
                        print("Nenhum navio na linha.")
                elif(escolha == 2):
                    coluna = int(input("\n Qual coluna você deseja ver?"))
                    if any(valor in [1, 2, 3] for valor in inimigo[coluna]):
                        print("Radar detectou navio na coluna!")
                    else:
                        print("Nenhum navio na coluna.")
            
        elif(resposta == 6):
            player = int(input("\n Qual jogador eu sou (1 ou 2?)"))
            if(player == 1):
                print(f"\n A pontuação do player 1 é de {pontos1} pontos")
            if(player == 2):
                print(f"\n A pontuação do player 2 é de {pontos2} pontos")