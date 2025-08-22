from Tamagochi import *
from classes import Folhitchi, Sonitchi, Docitchi

def main():
    print("Bem-vindo(a), hora de cuidar do seu tamagochi")
    
    while True:
        print("\nVamos escolher o tipo do seu tamagochi!")
        print("Ao escolher você pode ver uma breve descrição sobre cada Tamagochi")
        escolha = int(input("\n 1-🌿 Folhitchi\n 2-🌙 Sonitchi\n 3-🍰 Docitchi\n→ "))

        #Vai gerar o jogo para o tipo Folhitchi
        if escolha == 1:
            Folhitchi.descricao()
            print("Deseja jogar com esse Tamagochi?\n")
            opcao = int(input(" 1-Continuar\n 2-Voltar\n→ "))
            if opcao == 1:
                especie = 1
                break
        
        #Vai gerar  o jogo para o tipo Sonitchi
        if escolha == 2:
            Sonitchi.descricao()
            print("Deseja jogar com esse Tamagochi?\n")
            opcao = int(input(" 1-Continuar\n 2-Voltar\n→ "))
            if opcao == 1:
                especie = 2
                break

        #Vai gerar o jogo para o tipo Docitchi
        if escolha == 3:
            Docitchi.descricao()
            print("Deseja jogar com esse Tamagochi?\n")
            opcao = int(input(" 1-Continuar\n 2-Voltar\n→ "))
            if opcao == 1:
                especie = 3
                break

    print("\n------------- Vamos escolher o nome! -------------")       
    nome = input("Qual será o nome do seu bichinho?: ")
    while True:
        escolha = int(input(f"\nO nome será {nome}, dejesa confirmar?\n1- Sim\n2- Não\n→ "))
        if escolha == 1:
            break
        else:
            nome = input("\nQual será o nome do seu bichinho?: ")

    if especie == 1:
        meu_tamagochi = Folhitchi(nome)

    elif especie == 2:
        meu_tamagochi = Sonitchi(nome)

    elif especie == 3:
        meu_tamagochi = Docitchi(nome)

        
    dia = 0  
 
    while True:        
        meu_tamagochi.imprimir()
        print(" Humor: ", meu_tamagochi.getHumor())
 
 
        print("\nO que você deseja fazer agora?")
        escolha = int(input("1- Alimentar\n2- Brincar\n3- Sair\n→ "))
 
        #Alimentar
        if escolha == 1:
            print(f"---------- Geladeira ----------\nQual comida você deseja dar para {nome}?\n")
            meu_tamagochi.geladeira()
            comida = int(input("→ "))
            if comida == 1:
                meu_tamagochi.alimentar(4)
            elif comida == 2:
                meu_tamagochi.alimentar(8)
            elif comida == 3:
                meu_tamagochi.alimentar(10)
                
            else:
                print("Opção inválida!")    
            
 
        #Brincar
        elif escolha == 2:
            print("\nQual atividade você deseja fazer?")
            meu_tamagochi.atividades()
            atv = int(input("→ "))
            if atv == 1:
                meu_tamagochi.brincar(4, 0)
            elif atv == 2:
                meu_tamagochi.brincar(8, 8)
            elif atv == 3:
                meu_tamagochi.brincar(10, 10)
            else:
                print("Opção inválida!") 
 
        # Escolher sair
        elif escolha == 3:
            print("\nTem certeza que deseja sair?")
            escolha = int(input("1- Sim\n2- não\n→ "))
 
            if escolha == 1:
                print("Até mais!")
                break
 
        else:
            print("Escolha inválida")

        meu_tamagochi.tempoPassando()  
        dia +=1
        print(f"--------------- Fim do {dia}° dia ---------------")

        if meu_tamagochi.saude <=40:
            print("Estou morrendo! Cuide de mim!")

        if meu_tamagochi.saude <=0:
            print(f"\n\n--------------- {meu_tamagochi.nome} morreu pois sua saúde zerou ---------------")
            break

          
       
 
if __name__ == "__main__":
    main()