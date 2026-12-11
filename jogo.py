from personagem import Mago, Guerreiro, Curandeiro#Pedro Lucas Fernandes
from guilda import Guilda, Inimigo

# Criando a guilda ffff
guilda = Guilda("Lobos de Prata", 3)

mago = Mago("Kael", 100, 20)
guerreiro = Guerreiro("Thorn", 120, 25)
curandeiro = Curandeiro("Mira", 90, 15)

guilda.adicionar(mago)
guilda.adicionar(guerreiro)
guilda.adicionar(curandeiro)

# Criando o inimigo
inimigo = Inimigo("Goblin Rei", 150, 15)

turnos = 0

while True:

    print("\nA guilda Lobos de Prata enfrenta Goblin Rei!")
    print("1 - Ver a guilda")
    print("2 - Atacar o inimigo")
    print("3 - Curar a guilda")
    print("4 - Ver o placar")
    print("0 - Sair")

    escolha = input("Escolha: ")

    if escolha == "1":
        guilda.relatorio()

    elif escolha == "2":
        guilda.atacar_todos(inimigo)

        if inimigo.esta_vivo():
            inimigo.atacar_guilda(guilda)

        turnos += 1

    elif escolha == "3":
        guilda.curar_todos(20)
        print("A guilda foi curada!")

    elif escolha == "4":
        print("Turnos:", turnos)
        print("Vida do inimigo:", inimigo.get_vida())
        print("Vida da guilda:", guilda.vida_total())

    elif escolha == "0":
        print("Até a próxima!")
        break

    else:
        print("Opção inválida!")

    if not inimigo.esta_vivo():
        print("Vitória! O inimigo foi derrotado!")
        break

    if guilda.foi_derrotada():
        print("Derrota! A guilda caiu!")
        break

print("Fim de jogo!")

