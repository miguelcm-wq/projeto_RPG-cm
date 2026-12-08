import random

from util import limpa_tela
from personagem import mostrar_personagem, rolagem_ataque_personagem, calcular_dano_personagem, curar_personagem
from oponentes import (
    goblin_ficha as criar_goblin_ficha,
    vampira_funcao as criar_vampira_ficha,
)
from audio import tocar_som


def recuperar_no_hotel(personagem_ficha):
    custo = 60
    moedas_antes = personagem_ficha["moedas"]
    personagem_ficha["moedas"] = max(0, moedas_antes - custo)

    base_vida = personagem_ficha["base_vida_max"]
    personagem_ficha["vida_max"] = base_vida
    personagem_ficha["vida_atual"] = base_vida
    personagem_ficha["bonus_esquiva"] = 0
    personagem_ficha["bonus_defesa"] = 0
    personagem_ficha["bonus_vida"] = 0
    personagem_ficha["bonus_congelamento"] = 0

    print("\nA recepcionista do hotel cuida de seus ferimentos.")
    print(
        f"A recepcionista pegou {min(custo, moedas_antes)} moedas "
        "pelos cuidados médicos."
    )
    print(
        f'{personagem_ficha["nome"]} acorda recuperado, '
        f'com {personagem_ficha["vida_atual"]} / '
        f'{personagem_ficha["vida_max"]} de vida.'
    )
    input("\nCONTINUAR?")


def aplicar_buffs_temporarios(personagem_ficha):
    estado_original = {
        "vida_max": personagem_ficha["vida_max"],
        "esquiva": personagem_ficha["esquiva"],
        "defesa": personagem_ficha["defesa"],
    }
    personagem_ficha["vida_max"] += personagem_ficha["bonus_vida"]
    personagem_ficha["vida_atual"] += personagem_ficha["bonus_vida"]
    personagem_ficha["esquiva"] += personagem_ficha["bonus_esquiva"]
    personagem_ficha["defesa"] += personagem_ficha["bonus_defesa"]
    personagem_ficha["bonus_esquiva"] = 0
    personagem_ficha["bonus_defesa"] = 0
    personagem_ficha["bonus_vida"] = 0
    return estado_original


def remover_buffs_temporarios(personagem_ficha, estado_original):
    vida_perdida = personagem_ficha["vida_max"] - personagem_ficha["vida_atual"]
    personagem_ficha["vida_max"] = estado_original["vida_max"]
    personagem_ficha["vida_atual"] = max(
        0,
        estado_original["vida_max"] - vida_perdida
    )
    personagem_ficha["esquiva"] = estado_original["esquiva"]
    personagem_ficha["defesa"] = estado_original["defesa"]
    personagem_ficha["bonus_congelamento"] = 0

def batalha_goblin_nv1(personagem_ficha):
    goblin_ficha, rolagem_ataque_goblin, calcular_dano_goblin = criar_goblin_ficha()
    estado_original = aplicar_buffs_temporarios(personagem_ficha)
    congelado = personagem_ficha["bonus_congelamento"] > 0
    if congelado:
        personagem_ficha["bonus_congelamento"] = 0
    limpa_tela()
    mostrar_personagem(personagem_ficha)
    print('=== VS ===')
    print('Goblin'.center(10))
    print(f'Vida: {goblin_ficha["vida_atual"]}'.center(10))
    input('\nCOMEÇAR BATALHA?')
    while(True):
        terminar_combate = False
        limpa_tela()
        if congelado:
            print("\nA poção congelou o Goblin por uma rodada.")
            congelado = False
        else:
            print('Goblin ataca:')
            print(f'Vida: {goblin_ficha["vida_atual"]}')
            resultado_goblin = rolagem_ataque_goblin(goblin_ficha)
            if (resultado_goblin >= personagem_ficha["esquiva"]):
                print('\nGoblin te acerta!')
                dano_goblin = calcular_dano_goblin(goblin_ficha, resultado_goblin) - personagem_ficha["defesa"]
                if (dano_goblin < 0):
                    dano_goblin = 0
                personagem_ficha["vida_atual"] -= dano_goblin
            else:
                print('\nGoblin erra!')

        if (personagem_ficha["vida_atual"] <= 0):
            print('\nVocê morreu!')
            tocar_som("Efeito Sonoro - Perder Batalha.mp3", esperar=True)
            remover_buffs_temporarios(personagem_ficha, estado_original)
            recuperar_no_hotel(personagem_ficha)
            return False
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
            menu_personagem = input('Digite: ').strip()

            if menu_personagem == "1":
                limpa_tela()
                while(True):
                    print(f'Ataque: {personagem_ficha["dano"]} de dano')
                    print('\nQuer mesmo fazer isso?')
                    print('[1] Sim')
                    print('[2] Não')
                    certeza_atacar_personagem = input('Digite: ').strip()
                    if certeza_atacar_personagem == "1":
                        resultado_personagem = rolagem_ataque_personagem(personagem_ficha)
                        if (resultado_personagem >= goblin_ficha["esquiva"]):
                            print(f'\n{personagem_ficha["nome"]} acerta o ataque!')
                            dano_personagem = calcular_dano_personagem(personagem_ficha, resultado_personagem) - goblin_ficha["defesa"]
                            if (dano_personagem < 0):
                                dano_personagem = 0
                            goblin_ficha["vida_atual"] -= dano_personagem
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        else:
                            print(f'\n{personagem_ficha["nome"]} errou o ataque!')
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                    elif certeza_atacar_personagem == "2":
                        break
                    else:
                        print('\nAlgo deu errado!')
                        print('Tente novamente')

            elif menu_personagem == "2":
                if (personagem_ficha["pocao_cura"] == 0):
                    print('\nVocê não tem poções de cura!')
                    input('\nVOLTAR?')
                else:
                    while(True):
                        print('\nQuer mesmo fazer isso?')
                        print('[1] Sim')
                        print('[2] Não')
                        certeza_curar_personagem = input('Digite: ').strip()
                        if certeza_curar_personagem == "1":
                            curar_personagem(personagem_ficha)
                            input('\nPRÓXIMA RODADA?')
                            terminar_rodada = True
                            break
                        elif certeza_curar_personagem == "2":
                            break
                        else:
                            print('\nAlgo deu errado!')
                            print('Tente novamente')

            elif menu_personagem == "3":
                terminar_combate = True
                remover_buffs_temporarios(personagem_ficha, estado_original)
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente') 

            if (goblin_ficha["vida_atual"] <= 0):
                terminar_combate = True
                remover_buffs_temporarios(personagem_ficha, estado_original)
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
            if terminar_rodada:
                break

        if terminar_combate:
            break


def batalha_vampira(personagem_ficha):
    vampira_ficha, _, _, escolher_ataque_vampira = criar_vampira_ficha(
        personagem_ficha
    )
    estado_original = aplicar_buffs_temporarios(personagem_ficha)
    congelado = personagem_ficha["bonus_congelamento"] > 0
    if congelado:
        personagem_ficha["bonus_congelamento"] = 0

    limpa_tela()
    mostrar_personagem(personagem_ficha)
    print("=== VS ===")
    print("Vampira".center(10))
    print(f'Vida: {vampira_ficha["vida_atual"]}'.center(10))
    input("\nCOMEÇAR BATALHA?")

    while vampira_ficha["vida_atual"] > 0:
        limpa_tela()
        print(f'Vida da vampira: {vampira_ficha["vida_atual"]}')
        print(
            f'Sua vida: {personagem_ficha["vida_atual"]} / '
            f'{personagem_ficha["vida_max"]}'
        )
        print("\n=== ESCOLHA AÇÃO ===")
        print("[1] Atacar")
        print("[2] Curar")
        print("[3] Fugir")
        escolha = input("Digite: ").strip()

        if escolha == "1":
            rolagem = random.randint(1, 20)
            dano_base = personagem_ficha["dano"]
            if rolagem == 20:
                dano = max(0, dano_base * 2 - vampira_ficha["defesa"])
                print("\n=== ATAQUE CRÍTICO ===")
            elif rolagem + personagem_ficha["ataque"] >= vampira_ficha["esquiva"]:
                dano = max(0, dano_base - vampira_ficha["defesa"])
                print(f"\nVocê acertou a vampira e causou {dano} de dano.")
            else:
                dano = 0
                print("\nVocê errou o ataque.")

            vampira_ficha["vida_atual"] -= dano
        elif escolha == "2":
            if personagem_ficha["pocao_cura"] <= 0:
                print("\nVocê não tem poções de cura.")
                input("\nCONTINUAR?")
                continue

            curar_personagem(personagem_ficha)
        elif escolha == "3":
            remover_buffs_temporarios(personagem_ficha, estado_original)
            print("\nVocê fugiu da batalha.")
            return False
        else:
            print("\nOpção inválida.")
            input("\nCONTINUAR?")
            continue

        if vampira_ficha["vida_atual"] <= 0:
            break

        if congelado:
            print("\nA poção congelou a Vampira por uma rodada.")
            congelado = False
        else:
            dano_vampira = escolher_ataque_vampira()
            personagem_ficha["vida_atual"] -= dano_vampira
            print(
                f'\nA vampira causou {dano_vampira} de dano. '
                f'Sua vida: {personagem_ficha["vida_atual"]}.'
            )

        if personagem_ficha["vida_atual"] <= 0:
            print("\nVocê foi derrotado!")
            tocar_som("Efeito Sonoro - Perder Batalha.mp3", esperar=True)
            remover_buffs_temporarios(personagem_ficha, estado_original)
            recuperar_no_hotel(personagem_ficha)
            return False

        input("\nCONTINUAR?")

    remover_buffs_temporarios(personagem_ficha, estado_original)
    print("\nVocê derrotou a vampira!")
    tocar_som("Efeito Sonoro - Vencer Batalha.mp3", esperar=True)
    input("\nCONTINUAR?")
    return True


def batalha_generica(personagem_ficha, inimigo_ficha, ajuda_guarda=False):
    estado_original = aplicar_buffs_temporarios(personagem_ficha)
    congelado = personagem_ficha["bonus_congelamento"] > 0
    if congelado:
        personagem_ficha["bonus_congelamento"] = 0

    limpa_tela()
    mostrar_personagem(personagem_ficha)
    print("=== VS ===")
    print(inimigo_ficha["nome"].center(30))
    print(f'Vida: {inimigo_ficha["vida_atual"]}')
    input("\nCOMEÇAR BATALHA?")

    while inimigo_ficha["vida_atual"] > 0:
        limpa_tela()
        print(f'Vida de {inimigo_ficha["nome"]}: {inimigo_ficha["vida_atual"]}')
        print(
            f'Sua vida: {personagem_ficha["vida_atual"]} / '
            f'{personagem_ficha["vida_max"]}'
        )

        if congelado:
            print(f'\nA poção congelou {inimigo_ficha["nome"]} por uma rodada.')
            congelado = False
        else:
            rolagem = random.randint(1, 20)
            acerto = rolagem + inimigo_ficha["ataque"]
            if acerto >= personagem_ficha["esquiva"] or rolagem == 20:
                dano = inimigo_ficha["dano"]
                if rolagem == 20:
                    dano *= 2
                dano = max(0, dano - personagem_ficha["defesa"])
                personagem_ficha["vida_atual"] -= dano
                print(f'\n{inimigo_ficha["nome"]} causou {dano} de dano.')
            else:
                print(f'\n{inimigo_ficha["nome"]} errou o ataque.')

        if personagem_ficha["vida_atual"] <= 0:
            print("\nVocê foi derrotado!")
            tocar_som("Efeito Sonoro - Perder Batalha.mp3", esperar=True)
            remover_buffs_temporarios(personagem_ficha, estado_original)
            recuperar_no_hotel(personagem_ficha)
            return False

        print("\n=== ESCOLHA AÇÃO ===")
        print("[1] Atacar")
        print("[2] Usar poção de cura")
        print("[3] Fugir")
        escolha = input("Digite: ").strip()

        if escolha == "1":
            rolagem = random.randint(1, 20)
            if rolagem == 20:
                dano = personagem_ficha["dano"] * 2
                print("\n=== ATAQUE CRÍTICO ===")
            elif rolagem + personagem_ficha["ataque"] >= inimigo_ficha["esquiva"]:
                dano = personagem_ficha["dano"]
            else:
                dano = 0

            dano = max(0, dano - inimigo_ficha["defesa"])
            inimigo_ficha["vida_atual"] -= dano
            if dano:
                print(f"\nVocê causou {dano} de dano.")
            else:
                print("\nVocê errou o ataque.")
        elif escolha == "2":
            if personagem_ficha["pocao_cura"] <= 0:
                print("\nVocê não tem poções de cura.")
            else:
                curar_personagem(personagem_ficha)
        elif escolha == "3":
            remover_buffs_temporarios(personagem_ficha, estado_original)
            print("\nVocê fugiu da batalha.")
            return False
        else:
            print("\nOpção inválida.")

        if ajuda_guarda and inimigo_ficha["vida_atual"] > 0:
            dano_guarda = random.randint(3, 5)
            inimigo_ficha["vida_atual"] -= dano_guarda
            print(f"\nO guarda ajuda e causa {dano_guarda} de dano.")

        input("\nCONTINUAR?")

    remover_buffs_temporarios(personagem_ficha, estado_original)
    print(f'\nVocê derrotou {inimigo_ficha["nome"]}!')
    personagem_ficha["moedas"] += inimigo_ficha["recompensa_moeda"]
    personagem_ficha["xp"] += inimigo_ficha["recompensa_xp"]
    print(
        f'Recompensa: {inimigo_ficha["recompensa_moeda"]} moedas '
        f'e {inimigo_ficha["recompensa_xp"]} XP.'
    )
    tocar_som("Efeito Sonoro - Vencer Batalha.mp3", esperar=True)
    input("\nCONTINUAR?")
    return True