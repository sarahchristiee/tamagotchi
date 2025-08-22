class Tamagochi():
    def __init__(self, nome):
        self.nome = nome
        self.fome = 0
        self.saude = 100
        self.idade = 0
        self.tedio = 0
 
    def alimentar(self, quantidade):
            self.fome -= quantidade
            self.tedio += 2
            if self.saude < 100:
                self.saude += 10
            print(f"--------------- {self.nome} comeu tudo! ---------------\n")            
 
    def brincar(self, quantidade):
        self.tedio -= quantidade
        self.fome += 2
        print(f"--------------- {self.nome} se divetiu muito! ---------------\n") 
 
    def getHumor(self):
        return 100 - ((self.fome + self.tedio)/2)
      
 
    def vida(self):
        if (self.fome > 50 and self.fome <= 60) or (self.tedio > 50 and self.tedio <=60):
            self.saude -= 10
        elif (self.fome > 60 and self.fome <= 80) or (self.tedio > 60 and self.tedio <=80):
            self.saude -= 30
        elif (self.fome > 80 and self.fome <= 90) or (self.tedio > 80 and self.tedio <=90):
            self.saude -= 50
        elif (self.fome > 90) or (self.tedio > 90):
            self.saude -= 70  
        elif (self.fome > 99) or (self.tedio > 99):
            self.saude = 0 
 
    def tempoPassando(self):
        self.vida()
        self.idade += 0.5
        self.tedio += 2
        self.fome += 2
        self.tedio = min(max(0, self.tedio), 100)
        self.fome = min(max(0, self.fome), 100)
 
    def imprimir(self):
        print(f"\nStatus de {self.nome}\n Fome: {self.fome}\n Saúde: {self.saude}\n Idade: {self.idade}\n Tédio: {self.tedio}")

    def dormmir(self):
        print("Estou indo dormir, boa noite!")





