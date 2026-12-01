import random 
from personagem import personagem_ficha

def goblin_ficha():
    goblin_ficha = {
        "vida_max": 25,
        "vida_atual": 25,
        "ataque": 2,
        "defesa": 1,
        "esquiva": 8,
        "dano": 10,
        "recompensa_moeda": 10,
        "recompensa_xp": 5
    }

    def rolagem_ataque_goblin(goblin_ficha):
        import random
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print('\n=== CRÍTICO ===')
            resultado_goblin = 100
        else:
            resultado_goblin = numero_ataque + goblin_ficha["ataque"]
        return resultado_goblin

    def calcular_dano_goblin(goblin_ficha, resultado_goblin):
        if resultado_goblin == 100:
            print(f'\nDano: {goblin_ficha["dano"] * 2}')
            dano_goblin = goblin_ficha["dano"] * 2
        else:
            print(f'\nDano: {goblin_ficha["dano"]}')
            dano_goblin = goblin_ficha["dano"]
        return dano_goblin

    return goblin_ficha, rolagem_ataque_goblin, calcular_dano_goblin

def rei_caveira_gélido():
    rei_caveira_gélido_ficha = {
            "vida_max": 666,
            "vida_atual": 666,
            "ataque": 13,
            "defesa": 15,
            "esquiva": 15,
            "dano": 35,
            "recompensa_moeda": 150,
            "recompensa_xp": 100
        }

    def ataques_rei_caveira_gélido():
        def visao_do_desespero():
            Visao_do_desespero = random.randint(1, 20)
            print(f'\nO Rei Caveira Gélido usou Visão do Desespero! (Rolagem: {Visao_do_desespero})')

            if Visao_do_desespero <= 10 or Visao_do_desespero <= personagem_ficha["esquiva"]:
                print('\nVocê conseguiu esquivar do ataque!')
                return 0

            elif Visao_do_desespero 