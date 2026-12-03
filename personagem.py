personagem_ficha = {}

def mostrar_personagem(personagem_ficha):
    print('=' * 30)
    print(personagem_ficha["nome"].center(30))
    print(f'vida: {personagem_ficha["vida_atual"]} / {personagem_ficha["vida_max"]}')
    print(f'ataque: {personagem_ficha["ataque"]}')
    print(f'defesa: {personagem_ficha["defesa"]}')
    print(f'esquiva: {personagem_ficha["esquiva"]}')
    print('=' * 30)


def rolagem_ataque_personagem(personagem_ficha):
    input('\nRolar ataque?')
    import random
    numero_ataque = random.randint(1, 20)
    if(numero_ataque == 20):
        print('\n=== CRÍTICO ===')
        resultado_personagem = 100
    else:
        resultado_personagem = numero_ataque + personagem_ficha["ataque"]
        print(f'\nAtaque: {numero_ataque} + {personagem_ficha["ataque"]} = {resultado_personagem}')
    return resultado_personagem


def calcular_dano_personagem(personagem_ficha, resultado_personagem):
    import random
    dano_personagem = random.randint(personagem_ficha["dano_min"], personagem_ficha["dano_max"])
    if (resultado_personagem == 100):
        print(f'\nDano: {dano_personagem * 2}')
        dano_personagem *= 2
    else:
        print(f'\nDano: {dano_personagem}')
    return dano_personagem


def curar_personagem(personagem_ficha):
    personagem_ficha["pocao_cura"] -= 1
    personagem_ficha["vida_atual"] += 30
    if (personagem_ficha["vida_atual"] >= personagem_ficha["vida_max"]):
        personagem_ficha["vida_max"] = personagem_ficha["vida_atual"]
        print(f'\nSua vida: {personagem_ficha["vida_atual"]}')
    else:
        pass
    print(f'\nSua vida: {personagem_ficha["vida_atual"]}')


def verificar_nivel(personagem_ficha):
    xp_necessario = personagem_ficha["nivel"] * 50
    while(True):
        if (personagem_ficha["xp"] >= xp_necessario):
            personagem_ficha["xp"] -= xp_necessario
            personagem_ficha["nivel"] += 1
            print('=' * 30)
            print('!SUBIU DE NÍVEL!'.center(30))
            print(f'Novo nível: {personagem_ficha["nivel"]}'.center(30))
            print('=' * 30)
            upar_nivel(personagem_ficha)
            input('\nCONTINUAR?')
        else:
            break


def upar_nivel(personagem_ficha):
    import random
    combinacao = random.randint(1, 6)
    if (combinacao == 1):
        personagem_ficha["esquiva"] += 2
        personagem_ficha["vida_max"] += 10
    elif (combinacao == 2):
        personagem_ficha["esquiva"] += 3
        personagem_ficha["vida_max"] += 8
    elif (combinacao == 3):
        personagem_ficha["esquiva"] += 4
        personagem_ficha["vida_max"] += 5
    elif (combinacao == 4):
        personagem_ficha["esquiva"] += 2
        personagem_ficha["vida_atual"] += 4
        personagem_ficha["vida_max"] += 8
    elif (combinacao == 5):
        personagem_ficha["esquiva"] += 3
        personagem_ficha["vida_atual"] += 6
        personagem_ficha["vida_max"] += 5
    elif (combinacao == 6):
        personagem_ficha["esquiva"] += 4
        personagem_ficha["vida_atual"] += 4
        personagem_ficha["vida_max"] += 6