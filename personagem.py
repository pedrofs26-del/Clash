#Ana Maciel
class Personagem:

    def __init__(self, nome, vida, forca):
        self.nome = nome
        self.vida = vida
        self.forca = forca

    def get_vida(self):
        return self.vida

    def esta_vivo(self):
        return self.vida > 0

    def receber_dano(self, dano):
        self.vida = max(0, self.vida - dano)

    def curar(self, pontos):
        self.vida += pontos

    def atacar(self, alvo):
        alvo.receber_dano(self.forca)

    def __str__(self):
        return f"{self.nome} - vida: {self.vida} - força: {self.forca}"


class Mago(Personagem):

    def __init__(self, nome, vida, forca):
        super().__init__(nome, vida, forca)
        self.mana = 100

    def atacar(self, alvo):
        if self.mana >= 10:
            alvo.receber_dano(self.forca)
            self.mana -= 10
            print("O mago usou magia!")


class Guerreiro(Personagem):

    def __init__(self, nome, vida, forca):
        super().__init__(nome, vida, forca)
        self.escudo = 10

    def receber_dano(self, dano):
        dano_final = max(0, dano - self.escudo)
        self.vida = max(0, self.vida - dano_final)


class Curandeiro(Personagem):

    def __init__(self, nome, vida, forca):
        super().__init__(nome, vida, forca)

    def atacar(self, alvo):
        dano = max(1, self.forca // 2)
        alvo.receber_dano(dano)
        print("O curandeiro fez um ataque fraco!")

    def curar_outro(self, alvo):
        alvo.curar(20)
        print(f"{self.nome} curou {alvo.nome}!")

