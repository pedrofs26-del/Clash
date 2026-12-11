import random 

def caucular_dano(personagem):

    dano = random.randint(personagem.forca - 5,personagem.forca + 5)

    critico = random.randint (1,5)

    if critico == 1:
        dano = dano * 2
        print("Acerto Crítico")

    return dano 

def atacar_com_sorte(gulida,inimigo):

    membros = guilda.get_membros()

    for personagem in membros:
        if personagem.esta_vivo() and inimigo.esta_vivo():
              forca_original = personagem.forca 

            dano = caucular_dano(personagem)

        personagem.forca = dano
        personagem.atacar =

        
