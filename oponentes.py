import random 
from personagem import personagem_ficha

def goblin_funcao():
    goblin_ficha = {
        "vida_max": 10,
        "vida_atual": 10,
        "ataque": 1,
        "defesa": 1,
        "esquiva": 5,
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

    def calcular_dano_goblin(resultado_goblin):
        dano_goblin = random.randint(6, 7)
        if resultado_goblin == 100:
            print(f'\nDano: {dano_goblin * 2}')
            dano_goblin *= 2
        else:
            print(f'\nDano: {dano_goblin}')
        return dano_goblin

    return goblin_ficha, rolagem_ataque_goblin, calcular_dano_goblin


def goblin_medio_funcao():
    goblin_medio_ficha = {
        "vida_max": 20,
        "vida_atual": 20,
        "ataque": 3,
        "defesa": 2,
        "esquiva": 8,
        "recompensa_moeda": 15,
        "recompensa_xp": 10
    }

    def rolagem_ataque_goblin_medio(goblin_medio_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print('\n=== CRÍTICO ===')
            resultado_goblin_medio = 100
        else:
            resultado_goblin_medio = numero_ataque + goblin_medio_ficha["ataque"]
        return resultado_goblin_medio

    def calcular_dano_goblin_medio(resultado_goblin_medio):
        dano_goblin_medio = random.randint(8, 14)
        if resultado_goblin_medio == 100:
            print(f'\nDano: {dano_goblin_medio * 2}')
            dano_goblin_medio *= 2
        else:
            print(f'\nDano: {dano_goblin_medio}')
        return dano_goblin_medio

    return goblin_medio_ficha, rolagem_ataque_goblin_medio, calcular_dano_goblin_medio


def guarda_goblin_funcao():
    goblin_medio_ficha = {
        "vida_max": 30,
        "vida_atual": 30,
        "ataque": 3,
        "defesa": 4,
        "esquiva": 6,
        "recompensa_moeda": 20,
        "recompensa_xp": 20
    }

    def rolagem_ataque_guarda_goblin(guarda_goblin_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print('\n=== CRÍTICO ===')
            resultado_guarda_goblin = 100
        else:
            resultado_guarda_goblin = numero_ataque + guarda_goblin_ficha["ataque"]
        return resultado_guarda_goblin

    def calcular_dano_guarda_goblin(resultado_guarda_goblin):
        dano_guarda_goblin = random.randint(8, 18)
        if resultado_guarda_goblin == 100:
            print(f'\nDano: {dano_guarda_goblin * 2}')
            dano_guarda_goblin *= 2
        else:
            print(f'\nDano: {dano_guarda_goblin}')
        return dano_guarda_goblin

    return goblin_medio_ficha, rolagem_ataque_guarda_goblin, calcular_dano_guarda_goblin


def rei_goblin_funcao():
    rei_goblin_ficha = {
        "vida_max": 50,
        "vida_atual": 50,
        "ataque": 6,
        "defesa": 5,
        "esquiva": 12,
        "recompensa_moeda": 35,
        "recompensa_xp": 25
    }

    def rolagem_ataque_rei_goblin(rei_goblin_ficha):
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print('\n=== CRÍTICO ===')
            resultado_rei_goblin = 100
        else:
            resultado_rei_goblin = numero_ataque + rei_goblin_ficha["ataque"]
        return resultado_rei_goblin

    def calcular_dano_rei_goblin(resultado_rei_goblin):
        dano_rei_goblin = random.randint(12, 20)
        if resultado_rei_goblin == 100:
            print(f'\nDano: {dano_rei_goblin * 2}')
            dano_rei_goblin *= 2
        else:
            print(f'\nDano: {dano_rei_goblin}')
        return dano_rei_goblin

    return rei_goblin_ficha, rolagem_ataque_rei_goblin, calcular_dano_rei_goblin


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

            elif Visao_do_desespero >= 11 and Visao_do_desespero <= 15:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'])
                print("\nVocê foi atingido pelo ataque! Por um momento, todos esses pensamentos ruins e desesperadores invadem sua mente.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

            elif Visao_do_desespero >= 16 and Visao_do_desespero <= 19:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'] * 1.5)
                print("\nVocê foi atingido pelo ataque! Por um breve momento, todos esses pensamentos ruins e desesperadores invadem sua mente.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido
            elif Visao_do_desespero == 20:
                critico_rei_caveira_gelido = rei_caveira_gélido_ficha['dano'] * 2
                print("\nVocê foi atingido pelo ataque! Por um momento, todos esses pensamentos ruins e desesperadores invadem sua mente.")
                print('Você leva {critico_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - critico_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

            return dano_luta_rei_caveira_gelido

        def ataque_espinhos_gelados():
            Ataque_espinhos_gelados = random.randint(1, 20)
            print(f'\nO Rei Caveira Gélido usou Ataque de Espinhos Gelados! (Rolagem: {Ataque_espinhos_gelados})')

            if Ataque_espinhos_gelados <= 10 or Ataque_espinhos_gelados <= personagem_ficha["esquiva"]:
                print('\nVocê conseguiu esquivar do ataque!')
                return 0

            elif Ataque_espinhos_gelados >= 11 and Ataque_espinhos_gelados <= 15:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'])
                print("\nVocê foi atingido pelo ataque! Uma onda de frio percorre seu corpo, causando dor intensa.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

            elif Ataque_espinhos_gelados >= 16 and Ataque_espinhos_gelados <= 19:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'] * 1.5)
                print("\nVocê foi atingido pelo ataque! Uma onda de frio percorre seu corpo, causando dor intensa.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido
            
            elif Ataque_espinhos_gelados == 20:
                critico_rei_caveira_gelido = rei_caveira_gélido_ficha['dano'] * 2
                print("\nVocê foi atingido pelo ataque! Uma onda de frio percorre seu corpo, causando dor intensa.")
                print('Você leva {critico_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - critico_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

        def ataque_de_osso():

            Ataque_de_osso = random.randint(1, 20)
            print(f'\nO Rei Caveira Gélido usou Ataque de Osso! (Rolagem: {Ataque_de_osso})')

            if Ataque_de_osso <= 10 or Ataque_de_osso <= personagem_ficha["esquiva"]:
                print('\nVocê conseguiu esquivar do ataque!')
                return 0

            elif Ataque_de_osso >= 11 and Ataque_de_osso <= 15:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'])
                print("\nVocê foi atingido pelo ataque! Um osso afiado perfura seu corpo, causando dor intensa.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

            elif Ataque_de_osso >= 16 and Ataque_de_osso <= 19:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'] * 1.5)
                print("\nVocê foi atingido pelo ataque! Um osso afiado perfura seu corpo, causando dor intensa.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido
            
            elif Ataque_de_osso == 20:
                critico_rei_caveira_gelido = rei_caveira_gélido_ficha['dano'] * 2
                print("\nVocê foi atingido pelo ataque! Um osso afiado perfura seu corpo, causando dor intensa.")
                print('Você leva {critico_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - critico_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

        def serra_congelada():
            Serra_congelada = random.randint(1, 20)
            print(f'\nO Rei Caveira Gélido usou Serra Congelada! (Rolagem: {Serra_congelada})')

            if Serra_congelada <= 10 or Serra_congelada <= personagem_ficha["esquiva"]:
                print('\nVocê conseguiu esquivar do ataque!')
                return 0

            elif Serra_congelada >= 11 and Serra_congelada <= 15:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'])
                print("\nVocê foi atingido pelo ataque! Uma serra congelada corta seu corpo, causando dor intensa.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

            elif Serra_congelada >= 16 and Serra_congelada <= 19:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'] * 1.5)
                print("\nVocê foi atingido pelo ataque! Uma serra congelada corta seu corpo, causando dor intensa.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido
            
            elif Serra_congelada == 20:
                critico_rei_caveira_gelido = rei_caveira_gélido_ficha['dano'] * 2
                print("\nVocê foi atingido pelo ataque! Uma serra congelada corta seu corpo, causando dor intensa.")
                print('Você leva {critico_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - critico_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

        def reflexos_do_medo():
            Reflexos_do_medo = random.randint(1, 20)
            print(f'\nO Rei Caveira Gélido usou Reflexos do Medo! (Rolagem: {Reflexos_do_medo})')

            if Reflexos_do_medo <= 10 or Reflexos_do_medo <= personagem_ficha["esquiva"]:
                print('\nVocê conseguiu esquivar do ataque!')
                return 0

            elif Reflexos_do_medo >= 11 and Reflexos_do_medo <= 15:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'])
                print("\nVocê foi atingido pelo ataque! O medo paralisa seus movimentos, deixando você vulnerável.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

            elif Reflexos_do_medo >= 16 and Reflexos_do_medo <= 19:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'] * 1.5)
                print("\nVocê foi atingido pelo ataque! O medo paralisa seus movimentos, deixando você vulnerável.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido
            
            elif Reflexos_do_medo == 20:
                critico_rei_caveira_gelido = rei_caveira_gélido_ficha['dano'] * 2
                print("\nVocê foi atingido pelo ataque! O medo paralisa seus movimentos, deixando você vulnerável.")
                print('Você leva {critico_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - critico_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

        def quebra_gelo():
            Quebra_gelo = random.randint(1, 20)
            print(f'\nO Rei Caveira Gélido usou Quebra Gelo! (Rolagem: {Quebra_gelo})')

            if Quebra_gelo <= 10 or Quebra_gelo <= personagem_ficha["esquiva"]:
                print('\nVocê conseguiu esquivar do ataque!')
                return 0

            elif Quebra_gelo >= 11 and Quebra_gelo <= 15:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'])
                print("\nVocê foi atingido pelo ataque! Um pedaço de gelo quebra embaixo de você, e você caí na água gelada. Demorando pra voltar enquanto o frio te consome.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

            elif Quebra_gelo >= 16 and Quebra_gelo <= 19:
                dano_rei_caveira_gelido = random.randint(rei_caveira_gélido_ficha['dano'] * 1.5)
                print("\nVocê foi atingido pelo ataque! Um pedaço de gelo quebra embaixo de você, e você caí na água gelada. Demorando pra voltar enquanto o frio te consome.")
                print('Você leva {dano_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - dano_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido
            
            elif Quebra_gelo == 20:
                critico_rei_caveira_gelido = rei_caveira_gélido_ficha['dano'] * 2
                print("\nVocê foi atingido pelo ataque! Um pedaço de gelo quebra embaixo de você, e você caí na água gelada. Demorando pra voltar enquanto o frio te consome.")
                print('Você leva {critico_rei_caveira_gelido} pontos de dano.')
                dano_luta_rei_caveira_gelido = personagem_ficha["vida_atual"] - critico_rei_caveira_gelido
                return dano_luta_rei_caveira_gelido

        ataques = [visao_do_desespero, ataque_espinhos_gelados, ataque_de_osso, serra_congelada, reflexos_do_medo, quebra_gelo]
        ataque_escolhido = random.choice(ataques)
        return ataque_escolhido()

    def rolagem_ataque_rei_caveira_gélido(rei_caveira_gélido_ficha):
        import random
        numero_ataque = random.randint(1, 20)
        if numero_ataque == 20:
            print('\n=== CRÍTICO ===')
            resultado_rei_caveira_gélido = 100
        else:
            resultado_rei_caveira_gélido = numero_ataque + rei_caveira_gélido_ficha["ataque"]
        return resultado_rei_caveira_gélido

    def calcular_dano_rei_caveira_gélido(rei_caveira_gélido_ficha, resultado_rei_caveira_gélido):
        if resultado_rei_caveira_gélido == 100:
            print(f'\nDano: {rei_caveira_gélido_ficha["dano"] * 2}')
            dano_rei_caveira_gélido = rei_caveira_gélido_ficha["dano"] * 2
        else:
            print(f'\nDano: {rei_caveira_gélido_ficha["dano"]}')
            dano_rei_caveira_gélido = rei_caveira_gélido_ficha["dano"]
        return dano_rei_caveira_gélido

    def recompensa_rei_caveira_gélido(rei_caveira_gélido_ficha):
        print(f'\nVocê derrotou o Rei Caveira Gélido! Você recebe {rei_caveira_gélido_ficha["recompensa_moeda"]} moedas e {rei_caveira_gélido_ficha["recompensa_xp"]} pontos de experiência.')
        personagem_ficha["moedas"] += rei_caveira_gélido_ficha["recompensa_moeda"]
        personagem_ficha["xp"] += rei_caveira_gélido_ficha["recompensa_xp"]

    return (
        rei_caveira_gélido_ficha,
        ataques_rei_caveira_gélido,
        rolagem_ataque_rei_caveira_gélido,
        calcular_dano_rei_caveira_gélido,
        recompensa_rei_caveira_gélido,
    )