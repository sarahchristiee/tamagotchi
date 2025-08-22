from Tamagochi import *

######################################### FOLHITCHI ######################################################
class Folhitchi(Tamagochi):
    def __init__(self, nome):
        super().__init__(nome)
        self.zen = 100

    def imprimir(self):
        print(f"\nStatus de {self.nome}\n Tipo: Folhitchi \n Fome: {self.fome}\n Saúde: {self.saude}\n Idade: {self.idade}\n Tédio: {self.tedio}\n Zen: {self.zen}")

    def atividades(self):
            print(f"1- Brincar (-2 de tédio)\n2- Tomar sol (-4 de tédio e +4 de zen)\n3- Cuidar do terrário (-8 de tédio e +8 zen)\n")

    def descricao():
        print("\n🌿 Folhitchi: Esse tamagochi tem o status zen, ele precisa passar um tempo na natureza para se recuperar, e ele se alimenta apenas das frutinhas do seu jardim!")

    def geladeira(self):
        print(f"1- Cha (-2 da fome)\n2- Morangos (-4 da fome)\n3- Salada de frutas frescas (-8 da fome)\n")

    def brincar(self, quantidade, atvextra):
        self.zen += atvextra
        return super().brincar(quantidade)

    def tempoPassando(self):
        self.zen -= 2
        self.zen = min(max(0, self.zen), 100)
        return super().tempoPassando()






######################################### SONITCHI ######################################################
class Sonitchi(Tamagochi):
    def __init__(self, nome):
        super().__init__(nome)
        self.sono = 0

    def imprimir(self):
        print(f"\nStatus de {self.nome}\n Tipo: Sonitchi \n Fome: {self.fome}\n Saúde: {self.saude}\n Idade: {self.idade}\n Tédio: {self.tedio}\n Sono: {self.sono}")

    def geladeira(self):
        print(f"1- Copo de leite (-2 da fome)\n2- Cookie (-4 da fome)\n3- Bolachinhas (-8 da fome)\n")

    def atividades(self):
        print(f"1- Brincar (-2 de tédio)\n2- Ler historinha para dormir (-4 de tédio e -5 de sono)\n3- Sonequinha (-8 de tédio e -10 de sono\n")

    def descricao():
        print("\n🌙 Sonitchi: O Tamagochi soneca, ele está sempre com sono então é sempre bom deixar ele tirar uma sonea, atenção ao status de sono dele!")

    def brincar(self, quantidade, atvextra):
        self.sono -= atvextra
        return super().brincar(quantidade)

    def tempoPassando(self):
        self.sono += 2
        self.sono = min(max(0, self.sono), 100)
        return super().tempoPassando()






######################################## DOCITCHI #######################################################

class Docitchi(Tamagochi):
    def __init__(self, nome):
        super().__init__(nome)
        self.acucar = 0

    def imprimir(self):
        print(f"\nStatus de {self.nome}\n Tipo: Docitchi \n Fome: {self.fome}\n Saúde: {self.saude}\n Idade: {self.idade}\n Tédio: {self.tedio}\n Açucar: {self.acucar}")

    def geladeira(self):
        print(f"1- Cheesecake (-2 da fome)\n2- Cookie (-4 da fome)\n3- Açai de 1lt (-8 da fome)\n")

    def atividades(self):
            print(f"1- Brincar (-2 de tédio)\n2- Ler receitas na internet (-4 de tédio e -5 de Açucar)\n3- Cozinhar (-8 de tédio e -10 de Açucar)\n")

    def descricao():
        print("\n🍰 Docitchi: O tamagochi confeiteiro, ele sempre está com vontade de um docinho, independente de sua fome, se certifique de sua vontade de açucar esteja sempre baixa!")

    def brincar(self, quantidade, atvextra):
        self.acucar -= atvextra
        return super().brincar(quantidade)
    
    def tempoPassando(self):
        self.acucar += 2
        self.acucar = min(max(0, self.acucar), 100)
        return super().tempoPassando()  