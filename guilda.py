from personagem import Personagem #Julia Gonçalves Ribeiro


class Guilda:

    def __init__(self, nome, limite):
        self.nome = nome
        self.limite = limite
        self.membros = []

    def adicionar(self, personagem):
        if len(self.membros) < self.limite:
            self.membros.append(personagem)
            print("Personagem adicionado!")
        else:
            print("A guilda está cheia!")

    def get_membros(self):
        return self.membros

    def quantos_vivos(self):
        quantidade = 0

        for personagem in self.membros:
            if personagem.esta_vivo():
                quantidade += 1

        return quantidade

    def vida_total(self):
        total = 0

        for personagem in self.membros:
            total += personagem.get_vida()

        return total

    def relatorio(self):
        print("===== RELATÓRIO DA GUILDA =====")
        print("Nome:", self.nome)
        print("Membros:", len(self.membros))
        print("Personagens vivos:", self.quantos_vivos())
        print("Vida total:", self.vida_total())

        for personagem in self.membros:
            print(personagem)

    def atacar_todos(self, alvo):
        for personagem in self.membros:
            if personagem.esta_vivo():
                personagem.atacar(alvo)

    def curar_todos(self, pontos):
        for personagem in self.membros:
            if personagem.esta_vivo():
                personagem.curar(pontos)

    def foi_derrotada(self):
        if self.quantos_vivos() == 0:
            return True
        else:
            return False


class Inimigo(Personagem):

    def atacar_guilda(self, guilda):

        for personagem in guilda.get_membros():

            if personagem.esta_vivo():
                print("O inimigo está atacando!")
                self.atacar(personagem)
                return

        print("A guilda foi derrotada!")