import random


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

def vampira_funcao(personagem_ficha):
    vampira_ficha = {
        "vida_max":75,
        "vida_atual": 75,
        "ataque": 10,
        "defesa": 7,
        "esquiva": 10,
        "dano": 14,
        "recompensa_moeda": 0,
        "recompensa_xp": 0
    }

    def rolagem_ataque_vampira(vampira_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print('\n=== CRÍTICO ===')
            resultado_vampira = 100
        else:
            resultado_vampira = numero_ataque + vampira_ficha["ataque"]
        return resultado_vampira

    def calcular_dano_vampira(vampira_ficha, resultado_vampira):
        if resultado_vampira == 100:
            print(f'\nDano: {vampira_ficha["dano"] * 2}')
            dano_vampira = vampira_ficha["dano"] * 2
        else:
            print(f'\nDano: {vampira_ficha["dano"]}')
            dano_vampira = vampira_ficha["dano"]
        return dano_vampira

    def escolher_ataque_vampira():
        ataques = [
            "morder com sua mordida sanguinária",
            "atacar com seu impulso faminto",
            "atacar com seus olhos do abismo",
        ]
        print(f"\nA Vampira tenta te {random.choice(ataques)}!")
        rolagem = random.randint(1, 20)

        if rolagem <= 6 or rolagem <= personagem_ficha["esquiva"]:
            print("\nA Vampira errou o ataque!")
            return 0
        if rolagem == 20:
            print("\nA Vampira acertou um ataque crítico!")
            dano = vampira_ficha["dano"] * 2
        elif rolagem >= 15:
            print("\nA Vampira acertou um ataque bom!")
            dano = vampira_ficha["dano"] + 8
        else:
            print("\nA Vampira acertou o ataque!")
            dano = vampira_ficha["dano"]

        return max(0, dano - personagem_ficha["defesa"])

    return (
        vampira_ficha,
        rolagem_ataque_vampira,
        calcular_dano_vampira,
        escolher_ataque_vampira,
    )


def goblin_da_torre_ficha():
    goblin_ficha = {
        "nome": "Goblin da Torre",
        "vida_max": 45,
        "vida_atual": 45,
        "ataque": 4,
        "defesa": 2,
        "esquiva": 10,
        "dano": 12,
        "recompensa_moeda": 25,
        "recompensa_xp": 15,
    }

    def rolagem_ataque_goblin_da_torre(goblin_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print("\n=== CRÍTICO ===")
            return 100
        return numero_ataque + goblin_ficha["ataque"]

    def calcular_dano_goblin_da_torre(goblin_ficha, resultado_goblin):
        if resultado_goblin == 100:
            print(f'\nDano: {goblin_ficha["dano"] * 2}')
            return goblin_ficha["dano"] * 2
        print(f'\nDano: {goblin_ficha["dano"]}')
        return goblin_ficha["dano"]

    return (
        goblin_ficha,
        rolagem_ataque_goblin_da_torre,
        calcular_dano_goblin_da_torre,
    )


def goblin_da_caverna_ficha(nivel):
    goblins = {
        1: ("Goblin Iniciante", 25, 2, 1, 8, 8, 10, 5),
        2: ("Goblin Explorador", 34, 3, 2, 9, 9, 15, 8),
        3: ("Goblin Guerreiro", 48, 4, 2, 10, 11, 20, 12),
        4: ("Rei Goblin", 55, 4, 2, 10, 9, 35, 20),
    }
    nome, vida, ataque, defesa, esquiva, dano, moedas, xp = goblins[nivel]
    goblin_ficha = {
        "nome": nome,
        "vida_max": vida,
        "vida_atual": vida,
        "ataque": ataque,
        "defesa": defesa,
        "esquiva": esquiva,
        "dano": dano,
        "recompensa_moeda": moedas,
        "recompensa_xp": xp,
    }

    def rolagem_ataque_goblin(goblin_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print("\n=== CRÍTICO ===")
            return 100
        return numero_ataque + goblin_ficha["ataque"]

    def calcular_dano_goblin(goblin_ficha, resultado_goblin):
        if resultado_goblin == 100:
            print(f'\nDano: {goblin_ficha["dano"] * 2}')
            return goblin_ficha["dano"] * 2
        print(f'\nDano: {goblin_ficha["dano"]}')
        return goblin_ficha["dano"]

    return goblin_ficha, rolagem_ataque_goblin, calcular_dano_goblin


def esqueleto_congelado_ficha(nivel):
    esqueletos = {
        1: ("Esqueleto Congelado", 30, 3, 1, 9, 7, 12, 8),
        2: ("Esqueleto Congelado", 34, 3, 2, 9, 8, 15, 10),
        3: ("Esqueleto Congelado", 38, 4, 2, 10, 9, 18, 12),
        4: ("Esqueleto Congelado", 42, 4, 2, 10, 10, 20, 14),
        5: ("Esqueleto Congelado", 46, 5, 3, 11, 11, 22, 16),
        6: ("Guarda Esqueleto", 50, 5, 3, 11, 12, 25, 18),
    }
    nome, vida, ataque, defesa, esquiva, dano, moedas, xp = esqueletos[nivel]
    esqueleto_ficha = {
        "nome": nome,
        "vida_max": vida,
        "vida_atual": vida,
        "ataque": ataque,
        "defesa": defesa,
        "esquiva": esquiva,
        "dano": dano,
        "recompensa_moeda": moedas,
        "recompensa_xp": xp,
    }

    def rolagem_ataque_esqueleto(esqueleto_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print("\n=== CRÍTICO ===")
            return 100
        return numero_ataque + esqueleto_ficha["ataque"]

    def calcular_dano_esqueleto(esqueleto_ficha, resultado_esqueleto):
        if resultado_esqueleto == 100:
            print(f'\nDano: {esqueleto_ficha["dano"] * 2}')
            return esqueleto_ficha["dano"] * 2
        print(f'\nDano: {esqueleto_ficha["dano"]}')
        return esqueleto_ficha["dano"]

    return esqueleto_ficha, rolagem_ataque_esqueleto, calcular_dano_esqueleto


def esqueleto_bartender_ficha():
    bartender_ficha = {
        "nome": "Esqueleto Bartender",
        "vida_max": 75,
        "vida_atual": 75,
        "ataque": 5,
        "defesa": 3,
        "esquiva": 11,
        "dano": 10,
        "recompensa_moeda": 60,
        "recompensa_xp": 40,
    }

    def rolagem_ataque_bartender(bartender_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print("\n=== CRÍTICO ===")
            return 100
        return numero_ataque + bartender_ficha["ataque"]

    def calcular_dano_bartender(bartender_ficha, resultado_bartender):
        if resultado_bartender == 100:
            print(f'\nDano: {bartender_ficha["dano"] * 2}')
            return bartender_ficha["dano"] * 2
        print(f'\nDano: {bartender_ficha["dano"]}')
        return bartender_ficha["dano"]

    return bartender_ficha, rolagem_ataque_bartender, calcular_dano_bartender


def rei_caveira_ficha():
    rei_ficha = {
        "nome": "Rei Caveira Gélido",
        "vida_max": 90,
        "vida_atual": 90,
        "ataque": 6,
        "defesa": 3,
        "esquiva": 10,
        "dano": 12,
        "recompensa_moeda": 150,
        "recompensa_xp": 100,
    }

    def rolagem_ataque_rei(rei_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print("\n=== CRÍTICO ===")
            return 100
        return numero_ataque + rei_ficha["ataque"]

    def calcular_dano_rei(rei_ficha, resultado_rei):
        if resultado_rei == 100:
            print(f'\nDano: {rei_ficha["dano"] * 2}')
            return rei_ficha["dano"] * 2
        print(f'\nDano: {rei_ficha["dano"]}')
        return rei_ficha["dano"]

    return rei_ficha, rolagem_ataque_rei, calcular_dano_rei


def fantasma_ficha(tipo):
    fantasmas = {
        "palido": ("Fantasma Pálido", 32, 4, 2, 11, 10, 18, 10),
        "nevoa": ("Fantasma da Névoa", 42, 5, 3, 12, 12, 22, 14),
        "abismo": ("Fantasma do Abismo", 52, 6, 3, 13, 15, 28, 18),
    }
    nome, vida, ataque, defesa, esquiva, dano, moedas, xp = fantasmas[tipo]
    fantasma_ficha = {
        "nome": nome,
        "vida_max": vida,
        "vida_atual": vida,
        "ataque": ataque,
        "defesa": defesa,
        "esquiva": esquiva,
        "dano": dano,
        "recompensa_moeda": moedas,
        "recompensa_xp": xp,
    }

    def rolagem_ataque_fantasma(fantasma_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print("\n=== CRÍTICO ===")
            return 100
        return numero_ataque + fantasma_ficha["ataque"]

    def calcular_dano_fantasma(fantasma_ficha, resultado_fantasma):
        if resultado_fantasma == 100:
            print(f'\nDano: {fantasma_ficha["dano"] * 2}')
            return fantasma_ficha["dano"] * 2
        print(f'\nDano: {fantasma_ficha["dano"]}')
        return fantasma_ficha["dano"]

    return fantasma_ficha, rolagem_ataque_fantasma, calcular_dano_fantasma