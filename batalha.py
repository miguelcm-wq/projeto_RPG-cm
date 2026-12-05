from util import limpa_tela
from personagem import personagem_ficha, mostrar_personagem, rolagem_ataque_personagem, calcular_dano_personagem, curar_personagem, verificar_nivel
from oponentes import goblin_funcao, goblin_medio_funcao, guarda_goblin_funcao, rei_goblin_funcao,rei_caveira_gélido
from audio import tocar_som
import random


def batalha_goblin_nv1(personagem_ficha):
    goblin_ficha, rolagem_ataque_goblin, calcular_dano_goblin = goblin_funcao()
    limpa_tela()
    pocoes_usadas = 0
    mostrar_personagem(personagem_ficha)
    print('=== VS ===')
    print('Goblin'.center(10))
    print(f'Vida: {goblin_ficha["vida_atual"]}'.center(10))
    input('\nCOMEÇAR BATALHA?')
    while(True):
        terminar_combate = False
        limpa_tela()
        print('Goblin ataca:')
        print(f'Vida: {goblin_ficha["vida_atual"]}')
        resultado_goblin = rolagem_ataque_goblin(goblin_ficha)
        if (resultado_goblin >= personagem_ficha["esquiva"]):
            print('\nGoblin te acerta!')
            dano_goblin = calcular_dano_goblin(resultado_goblin) - personagem_ficha["defesa"]
            if (dano_goblin < 0):
                dano_goblin = 0
            else:
                pass
            personagem_ficha["vida_atual"] -= dano_goblin
        else:
            print('\nGoblin erra!')

        if (personagem_ficha["vida_atual"] <= 0):
            print('\nVocê morreu!')
            personagem_ficha["vida_atual"] = personagem_ficha["vida_max"]
            goblin_ficha["vida_atual"] = goblin_ficha["vida_max"]
            pocoes_usadas += personagem_ficha["pocao_cura"]
            pocoes_usadas = 0
            input('\nRECOMEÇAR BATALHA?')
        else:
            print(f'\nSua vida: {personagem_ficha["vida_atual"]} / {personagem_ficha["vida_max"]}')
            input('\nCONTINUAR?')

        while(True):
            limpa_tela()
            terminar_rodada = False
            print(f'{personagem_ficha["nome"]} ataca:')
            mostrar_personagem(personagem_ficha)
            print('\n=== ESCOLHA AÇÃO ===')
            print('[1] Atacar')
            print('[2] Curar')
            print('[3] Sair')
            menu_personagem = input('Digite: ')

            if (menu_personagem == '1'):
                limpa_tela()
                while(True):
                    limpa_tela()
                    print(f'Ataque: Entre {personagem_ficha["dano_min"]} e {personagem_ficha["dano_max"]} de dano')
                    print('\nQuer mesmo fazer isso?')
                    print('[1] Sim')
                    print('[2] Não')
                    certeza_atacar_personagem = input('Digite: ')
                    if (certeza_atacar_personagem == '1'):
                        resultado_personagem = rolagem_ataque_personagem(personagem_ficha)
                        if (resultado_personagem >= goblin_ficha["esquiva"]):
                            print(f'\n{personagem_ficha["nome"]} acerta o ataque!')
                            dano_personagem = calcular_dano_personagem(personagem_ficha, resultado_personagem) - goblin_ficha["defesa"]
                            if (dano_personagem < 0):
                                dano_personagem = 0
                            else:
                                pass
                            goblin_ficha["vida_atual"] -= dano_personagem
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        else:
                            print(f'\n{personagem_ficha["nome"]} errou o ataque!')
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                    elif (certeza_atacar_personagem == '2'):
                        break
                    else:
                        print('\nAlgo deu errado!')
                        print('Tente novamente')

            elif (menu_personagem == '2'):
                if (personagem_ficha["pocao_cura"] == 0):
                    print('\nVocê não tem poções de cura!')
                    input('\nVOLTAR?')
                else:
                    while(True):
                        limpa_tela()
                        print('\nQuer mesmo fazer isso?')
                        print('[1] Sim')
                        print('[2] Não')
                        certeza_curar_personagem = input('Digite: ')
                        if (certeza_curar_personagem == '1'):
                            curar_personagem(personagem_ficha)
                            pocoes_usadas += 1
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        elif (certeza_curar_personagem == '2'):
                            break
                        else:
                            print('\nAlgo deu errado!')
                            print('Tente novamente')

            elif(menu_personagem == '3'):
                terminar_combate = True
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente') 

            if (goblin_ficha["vida_atual"] <= 0):
                terminar_combate = True
                limpa_tela()
                print('=' * 30)
                print('!VOCÊ VENCEU!'.center(30))
                print(f'!Você ganhou {goblin_ficha["recompensa_moeda"]} moedas!'.center(30))
                print(f'!Você ganhou {goblin_ficha["recompensa_xp"]} xp!'.center(30))
                print('=' * 30)
                personagem_ficha["moedas"] += goblin_ficha["recompensa_moeda"]
                personagem_ficha["xp"] += goblin_ficha["recompensa_xp"]
                tocar_som("Efeito Sonoro - Vencer Batalha.mp3", esperar=True)
                input('\nCONTINUAR?')
                limpa_tela()
                verificar_nivel(personagem_ficha)
                return 1
            else:
                pass

            if (terminar_rodada == True):
                break
            else:
                pass

        if (terminar_combate == True):
            break
        else:
            pass


def batalha_goblin_nv2(personagem_ficha):
    goblin_medio_ficha, rolagem_ataque_goblin_medio, calcular_dano_goblin_medio = goblin_medio_funcao()
    limpa_tela()
    pocoes_usadas = 0
    mostrar_personagem(personagem_ficha)
    print('=== VS ===')
    print('Goblin adulto'.center(10))
    print(f'Vida: {goblin_medio_ficha["vida_atual"]}'.center(10))
    input('\nCOMEÇAR BATALHA?')
    while(True):
        terminar_combate = False
        limpa_tela()
        print('Goblin adulto ataca:')
        print(f'Vida: {goblin_medio_ficha["vida_atual"]}')
        resultado_goblin_medio = rolagem_ataque_goblin_medio(goblin_medio_ficha)
        if (resultado_goblin_medio >= personagem_ficha["esquiva"]):
            print('\nGoblin adulto te acerta!')
            dano_goblin_medio = calcular_dano_goblin_medio(resultado_goblin_medio) - personagem_ficha["defesa"]
            if (dano_goblin_medio < 0):
                dano_goblin_medio = 0
            else:
                pass
            personagem_ficha["vida_atual"] -= dano_goblin_medio
        else:
            print('\nGoblin adulto erra!')

        if (personagem_ficha["vida_atual"] <= 0):
            print('\nVocê morreu!')
            personagem_ficha["vida_atual"] = personagem_ficha["vida_max"]
            goblin_medio_ficha["vida_atual"] = goblin_medio_ficha["vida_max"]
            pocoes_usadas += personagem_ficha["pocao_cura"]
            pocoes_usadas = 0
            input('\nRECOMEÇAR BATALHA?')
        else:
            print(f'\nSua vida: {personagem_ficha["vida_atual"]} / {personagem_ficha["vida_max"]}')
            input('\nCONTINUAR?')

        while(True):
            limpa_tela()
            terminar_rodada = False
            print(f'{personagem_ficha["nome"]} ataca:')
            mostrar_personagem(personagem_ficha)
            print('\n=== ESCOLHA AÇÃO ===')
            print('[1] Atacar')
            print('[2] Curar')
            print('[3] Sair')
            menu_personagem = input('Digite: ')

            if (menu_personagem == '1'):
                limpa_tela()
                while(True):
                    limpa_tela()
                    print(f'Ataque: Entre {personagem_ficha["dano_min"]} e {personagem_ficha["dano_max"]} de dano')
                    print('\nQuer mesmo fazer isso?')
                    print('[1] Sim')
                    print('[2] Não')
                    certeza_atacar_personagem = input('Digite: ')
                    if (certeza_atacar_personagem == '1'):
                        resultado_personagem = rolagem_ataque_personagem(personagem_ficha)
                        if (resultado_personagem >= goblin_medio_ficha["esquiva"]):
                            print(f'\n{personagem_ficha["nome"]} acerta o ataque!')
                            dano_personagem = calcular_dano_personagem(personagem_ficha, resultado_personagem) - goblin_medio_ficha["defesa"]
                            if (dano_personagem < 0):
                                dano_personagem = 0
                            else:
                                pass
                            goblin_medio_ficha["vida_atual"] -= dano_personagem
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        else:
                            print(f'\n{personagem_ficha["nome"]} errou o ataque!')
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                    elif (certeza_atacar_personagem == '2'):
                        break
                    else:
                        print('\nAlgo deu errado!')
                        print('Tente novamente')

            elif (menu_personagem == '2'):
                if (personagem_ficha["pocao_cura"] == 0):
                    print('\nVocê não tem poções de cura!')
                    input('\nVOLTAR?')
                else:
                    while(True):
                        limpa_tela()
                        print('\nQuer mesmo fazer isso?')
                        print('[1] Sim')
                        print('[2] Não')
                        certeza_curar_personagem = input('Digite: ')
                        if (certeza_curar_personagem == '1'):
                            curar_personagem(personagem_ficha)
                            pocoes_usadas += 1
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        elif (certeza_curar_personagem == '2'):
                            break
                        else:
                            print('\nAlgo deu errado!')
                            print('Tente novamente')

            elif(menu_personagem == '3'):
                terminar_combate = True
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente') 

            if (goblin_medio_ficha["vida_atual"] <= 0):
                terminar_combate = True
                limpa_tela()
                print('=' * 30)
                print('!VOCÊ VENCEU!'.center(30))
                print(f'!Você ganhou {goblin_medio_ficha["recompensa_moeda"]} moedas!'.center(30))
                print(f'!Você ganhou {goblin_medio_ficha["recompensa_xp"]} xp!'.center(30))
                print('=' * 30)
                personagem_ficha["moedas"] += goblin_medio_ficha["recompensa_moeda"]
                personagem_ficha["xp"] += goblin_medio_ficha["recompensa_xp"]
                tocar_som("Efeito Sonoro - Vencer Batalha.mp3", esperar=True)
                input('\nCONTINUAR?')
                limpa_tela()
                verificar_nivel(personagem_ficha)
                return 2
            else:
                pass

            if (terminar_rodada == True):
                break
            else:
                pass

        if (terminar_combate == True):
            break
        else:
            pass


def batalha_goblin_nv3(personagem_ficha):
    guarda_goblin_ficha, rolagem_ataque_guarda_goblin, calcular_dano_guarda_goblin = guarda_goblin_funcao()
    limpa_tela()
    pocoes_usadas = 0
    mostrar_personagem(personagem_ficha)
    print('=== VS ===')
    print('Guarda Goblin'.center(10))
    print(f'Vida: {guarda_goblin_ficha["vida_atual"]}'.center(10))
    input('\nCOMEÇAR BATALHA?')
    while(True):
        terminar_combate = False
        limpa_tela()
        print('Guarda Goblin ataca:')
        print(f'Vida: {guarda_goblin_ficha["vida_atual"]}')
        resultado_guarda_goblin = rolagem_ataque_guarda_goblin(guarda_goblin_ficha)
        if (resultado_guarda_goblin >= personagem_ficha["esquiva"]):
            print('\nGuarda Goblin te acerta!')
            dano_guarda_goblin = calcular_dano_guarda_goblin(resultado_guarda_goblin) - personagem_ficha["defesa"]
            if (dano_guarda_goblin < 0):
                dano_guarda_goblin = 0
            else:
                pass
            personagem_ficha["vida_atual"] -= dano_guarda_goblin
        else:
            print('\nGuarda Goblin erra!')

        if (personagem_ficha["vida_atual"] <= 0):
            print('\nVocê morreu!')
            personagem_ficha["vida_atual"] = personagem_ficha["vida_max"]
            guarda_goblin_ficha["vida_atual"] = guarda_goblin_ficha["vida_max"]
            pocoes_usadas += personagem_ficha["pocao_cura"]
            pocoes_usadas = 0
            input('\nRECOMEÇAR BATALHA?')
        else:
            print(f'\nSua vida: {personagem_ficha["vida_atual"]} / {personagem_ficha["vida_max"]}')
            input('\nCONTINUAR?')

        while(True):
            limpa_tela()
            terminar_rodada = False
            print(f'{personagem_ficha["nome"]} ataca:')
            mostrar_personagem(personagem_ficha)
            print('\n=== ESCOLHA AÇÃO ===')
            print('[1] Atacar')
            print('[2] Curar')
            print('[3] Sair')
            menu_personagem = input('Digite: ')

            if (menu_personagem == '1'):
                limpa_tela()
                while(True):
                    limpa_tela()
                    print(f'Ataque: Entre {personagem_ficha["dano_min"]} e {personagem_ficha["dano_max"]} de dano')
                    print('\nQuer mesmo fazer isso?')
                    print('[1] Sim')
                    print('[2] Não')
                    certeza_atacar_personagem = input('Digite: ')
                    if (certeza_atacar_personagem == '1'):
                        resultado_personagem = rolagem_ataque_personagem(personagem_ficha)
                        if (resultado_personagem >= guarda_goblin_ficha["esquiva"]):
                            print(f'\n{personagem_ficha["nome"]} acerta o ataque!')
                            dano_personagem = calcular_dano_personagem(personagem_ficha, resultado_personagem) - guarda_goblin_ficha["defesa"]
                            if (dano_personagem < 0):
                                dano_personagem = 0
                            else:
                                pass
                            guarda_goblin_ficha["vida_atual"] -= dano_personagem
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        else:
                            print(f'\n{personagem_ficha["nome"]} errou o ataque!')
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                    elif (certeza_atacar_personagem == '2'):
                        break
                    else:
                        print('\nAlgo deu errado!')
                        print('Tente novamente')

            elif (menu_personagem == '2'):
                if (personagem_ficha["pocao_cura"] == 0):
                    print('\nVocê não tem poções de cura!')
                    input('\nVOLTAR?')
                else:
                    while(True):
                        limpa_tela()
                        print('\nQuer mesmo fazer isso?')
                        print('[1] Sim')
                        print('[2] Não')
                        certeza_curar_personagem = input('Digite: ')
                        if (certeza_curar_personagem == '1'):
                            curar_personagem(personagem_ficha)
                            pocoes_usadas += 1
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        elif (certeza_curar_personagem == '2'):
                            break
                        else:
                            print('\nAlgo deu errado!')
                            print('Tente novamente')

            elif(menu_personagem == '3'):
                terminar_combate = True
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente') 

            if (guarda_goblin_ficha["vida_atual"] <= 0):
                terminar_combate = True
                limpa_tela()
                print('=' * 30)
                print('!VOCÊ VENCEU!'.center(30))
                print(f'!Você ganhou {guarda_goblin_ficha["recompensa_moeda"]} moedas!'.center(30))
                print(f'!Você ganhou {guarda_goblin_ficha["recompensa_xp"]} xp!'.center(30))
                print('=' * 30)
                personagem_ficha["moedas"] += guarda_goblin_ficha["recompensa_moeda"]
                personagem_ficha["xp"] += guarda_goblin_ficha["recompensa_xp"]
                tocar_som("Efeito Sonoro - Vencer Batalha.mp3", esperar=True)
                input('\nCONTINUAR?')
                limpa_tela()
                verificar_nivel(personagem_ficha)
                return 3
            else:
                pass

            if (terminar_rodada == True):
                break
            else:
                pass

        if (terminar_combate == True):
            break
        else:
            pass


def batalha_goblin_nv4(personagem_ficha):
    rei_goblin_ficha, rolagem_ataque_rei_goblin, calcular_dano_rei_goblin = rei_goblin_funcao()
    limpa_tela()
    pocoes_usadas = 0
    mostrar_personagem(personagem_ficha)
    print('=== VS ===')
    print('Rei Goblin'.center(10))
    print(f'Vida: {rei_goblin_ficha["vida_atual"]}'.center(10))
    input('\nCOMEÇAR BATALHA?')
    while(True):
        terminar_combate = False
        limpa_tela()
        print('Rei Goblin ataca:')
        print(f'Vida: {rei_goblin_ficha["vida_atual"]}')
        resultado_rei_goblin = rolagem_ataque_rei_goblin(rei_goblin_ficha)
        if (resultado_rei_goblin >= personagem_ficha["esquiva"]):
            print('\nRei Goblin te acerta!')
            dano_rei_goblin = calcular_dano_rei_goblin(resultado_rei_goblin) - personagem_ficha["defesa"]
            if (dano_rei_goblin < 0):
                dano_rei_goblin = 0
            else:
                pass
            personagem_ficha["vida_atual"] -= dano_rei_goblin
        else:
            print('\nRei Goblin erra!')

        if (personagem_ficha["vida_atual"] <= 0):
            print('\nVocê morreu!')
            personagem_ficha["vida_atual"] = personagem_ficha["vida_max"]
            rei_goblin_ficha["vida_atual"] = rei_goblin_ficha["vida_max"]
            pocoes_usadas += personagem_ficha["pocao_cura"]
            pocoes_usadas = 0
            input('\nRECOMEÇAR BATALHA?')
        else:
            print(f'\nSua vida: {personagem_ficha["vida_atual"]} / {personagem_ficha["vida_max"]}')
            input('\nCONTINUAR?')

        while(True):
            limpa_tela()
            terminar_rodada = False
            print(f'{personagem_ficha["nome"]} ataca:')
            mostrar_personagem(personagem_ficha)
            print('\n=== ESCOLHA AÇÃO ===')
            print('[1] Atacar')
            print('[2] Curar')
            print('[3] Sair')
            menu_personagem = input('Digite: ')

            if (menu_personagem == '1'):
                limpa_tela()
                while(True):
                    limpa_tela()
                    print(f'Ataque: Entre {personagem_ficha["dano_min"]} e {personagem_ficha["dano_max"]} de dano')
                    print('\nQuer mesmo fazer isso?')
                    print('[1] Sim')
                    print('[2] Não')
                    certeza_atacar_personagem = input('Digite: ')
                    if (certeza_atacar_personagem == '1'):
                        resultado_personagem = rolagem_ataque_personagem(personagem_ficha)
                        if (resultado_personagem >= rei_goblin_ficha["esquiva"]):
                            print(f'\n{personagem_ficha["nome"]} acerta o ataque!')
                            dano_personagem = calcular_dano_personagem(personagem_ficha, resultado_personagem) - rei_goblin_ficha["defesa"]
                            if (dano_personagem < 0):
                                dano_personagem = 0
                            else:
                                pass
                            rei_goblin_ficha["vida_atual"] -= dano_personagem
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        else:
                            print(f'\n{personagem_ficha["nome"]} errou o ataque!')
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                    elif (certeza_atacar_personagem == '2'):
                        break
                    else:
                        print('\nAlgo deu errado!')
                        print('Tente novamente')

            elif (menu_personagem == '2'):
                if (personagem_ficha["pocao_cura"] == 0):
                    print('\nVocê não tem poções de cura!')
                    input('\nVOLTAR?')
                else:
                    while(True):
                        limpa_tela()
                        print('\nQuer mesmo fazer isso?')
                        print('[1] Sim')
                        print('[2] Não')
                        certeza_curar_personagem = input('Digite: ')
                        if (certeza_curar_personagem == '1'):
                            curar_personagem(personagem_ficha)
                            pocoes_usadas += 1
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        elif (certeza_curar_personagem == '2'):
                            break
                        else:
                            print('\nAlgo deu errado!')
                            print('Tente novamente')

            elif(menu_personagem == '3'):
                terminar_combate = True
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente') 

            if (rei_goblin_ficha["vida_atual"] <= 0):
                terminar_combate = True
                limpa_tela()
                print('=' * 30)
                print('!VOCÊ VENCEU!'.center(30))
                print(f'!Você ganhou {rei_goblin_ficha["recompensa_moeda"]} moedas!'.center(30))
                print(f'!Você ganhou {rei_goblin_ficha["recompensa_xp"]} xp!'.center(30))
                print('=' * 30)
                personagem_ficha["moedas"] += rei_goblin_ficha["recompensa_moeda"]
                personagem_ficha["xp"] += rei_goblin_ficha["recompensa_xp"]
                tocar_som("Efeito Sonoro - Vencer Batalha.mp3", esperar=True)
                input('\nCONTINUAR?')
                limpa_tela()
                verificar_nivel(personagem_ficha)
                return 4
            else:
                pass

            if (terminar_rodada == True):
                break
            else:
                pass

        if (terminar_combate == True):
            break
        else:
            pass


def batalha_rei_caveira_gelido(personagem_ficha, rei_caveira_gelido_ficha):
    limpa_tela()
    mostrar_personagem(personagem_ficha)
    print('=== VS ===')
    print('Rei Caveira Gélido'.center(20))
    print(f'Vida: {rei_caveira_gelido_ficha["vida_atual"]}'.center(20))
    input('\nCOMEÇAR BATALHA?')

    while True:
        limpa_tela()
        print('Rei Caveira Gélido ataca:')
        resultado_rei = random.randint(1, 20) + rei_caveira_gelido_ficha["ataque"]

        if resultado_rei >= personagem_ficha["esquiva"]:
            print('\nO Rei Caveira Gélido te acerta!')
            dano_rei = rei_caveira_gelido_ficha["dano"] - personagem_ficha["defesa"]
            personagem_ficha["vida_atual"] -= max(dano_rei, 0)
        else:
            print('\nO Rei Caveira Gélido erra!')

        if personagem_ficha["vida_atual"] <= 0:
            print('\nVocê morreu!')
            personagem_ficha["vida_atual"] = personagem_ficha["vida_max"]
            rei_caveira_gelido_ficha["vida_atual"] = rei_caveira_gelido_ficha["vida_max"]
            input('\nRECOMEÇAR BATALHA?')
            continue

        print(f'\nSua vida: {personagem_ficha["vida_atual"]} / {personagem_ficha["vida_max"]}')
        input('\nCONTINUAR?')

        while True:
            limpa_tela()
            mostrar_personagem(personagem_ficha)
            print('\n=== ESCOLHA AÇÃO ===')
            print('[1] Atacar')
            print('[2] Curar')
            print('[3] Sair')
            menu_personagem = int(input('Digite: '))

            if menu_personagem == 1:
                resultado_personagem = rolagem_ataque_personagem(personagem_ficha)
                if resultado_personagem >= rei_caveira_gelido_ficha["esquiva"]:
                    dano_personagem = (
                        calcular_dano_personagem(personagem_ficha, resultado_personagem)
                        - rei_caveira_gelido_ficha["defesa"]
                    )
                    rei_caveira_gelido_ficha["vida_atual"] -= max(dano_personagem, 0)
                    print('\nVocê acerta o ataque!')
                else:
                    print('\nVocê erra o ataque!')
                terminar_rodada = True

            elif menu_personagem == 2:
                if personagem_ficha["pocao_cura"] == 0:
                    print('\nVocê não tem poções de cura!')
                else:
                    curar_personagem(personagem_ficha)
                terminar_rodada = True

            elif menu_personagem == 3:
                return

            else:
                print('\nOpção inválida!')
                continue

            if rei_caveira_gelido_ficha["vida_atual"] <= 0:
                limpa_tela()
                print('=' * 30)
                print('!VOCÊ VENCEU!'.center(30))
                print(f'!Você ganhou {rei_caveira_gelido_ficha["recompensa_moeda"]} moedas!'.center(30))
                print(f'!Você ganhou {rei_caveira_gelido_ficha["recompensa_xp"]} xp!'.center(30))
                print('=' * 30)
                personagem_ficha["moedas"] += rei_caveira_gelido_ficha["recompensa_moeda"]
                personagem_ficha["xp"] += rei_caveira_gelido_ficha["recompensa_xp"]
                tocar_som("Efeito Sonoro - Vencer Batalha.mp3", esperar=True)
                return

            if terminar_rodada:
                break