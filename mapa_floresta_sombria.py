from util import limpa_tela
from audio import parar_musica, tocar_musica
from mapa import (
    MAPA_FLORESTA,
    mostrar_mapa,
)
from mapa_frosthell import explorar_frosthell
from batalha import batalha_generica
from oponentes import goblin_da_torre_ficha, goblin_da_caverna_ficha


def explorar_floresta(nome, ficha):
    while True:
        limpa_tela()
        print('=' * 30)
        print('FLORESTA SOMBRIA'.center(30))
        print('=' * 30)
        print("[0] Voltar para Felltharia")
        print("[1] Torre de Vigia")
        print("[2] Casa da Bruxa")
        print("[3] Caverna dos Goblins")
        print("[4] Trilha Congelada")
        print("[m] Ver mapa")
        print("[s] Sair")

        escolha = input("Escolha: ").lower()

        if escolha == "0":
            return False
        elif escolha == "1":
            limpa_tela()
            chaves = ficha["chaves"]
            if chaves["torre_vigia"]:
                print("\nO guarda da torre agradece pela sua ajuda.")
                print("Você já concluiu a missão dele.")
            elif chaves["vencer_rei_goblin"]:
                texto = f"""
{nome}, você chega à torre de vigia esperando encontrar um guarda fazendo ronda.
Um goblin ataca o guarda! Você entra na luta e o guarda ajuda com ataques rápidos.
"""
                print(texto)
                goblin, _, _ = goblin_da_torre_ficha()
                if batalha_generica(ficha, goblin, ajuda_guarda=True):
                    print(
                        "\nO guarda te encara:\n"
                        "– Você parece ter grandes habilidades de luta."
                        "\n Vá à Guilda e escolha a missão da casa da vampira."
                        "\nA Aventureira explicará os detalhes."
                    )
                    chaves["torre_vigia"] = True
            else:
                print(f"\n{nome}, você encontra um guarda fazendo uma ronda.")
                print("No momento, não parece haver nada de importante aqui.")
            input("\nCONTINUAR?")
        elif escolha == "2":
            limpa_tela()
            chaves = ficha["chaves"]
            if not chaves["chave_casa_bruxa"]:
                print(f"\n{nome}, esta casa parece interessante, mas está trancada.")
                print("Você não possui uma chave para entrar.")
            else:
                print(f"\n{nome}, você encaixa a chave e abre a porta.")
                print(
                    "Entre poções desconhecidas, uma delas está marcada como "
                    "“Poção do Fogo”."
                )
                chaves["pocao_fogo"] = True
                print("\nVocê pegou a Poção do Fogo.")
            input("\nCONTINUAR?")
        elif escolha == "3":
            limpa_tela()
            print(f"\n{nome}, você entra na caverna dos goblins.")
            print("Quatro grupos de goblins bloqueiam o caminho.")
            input("\nPREPARAR-SE?")

            goblins = []
            for nivel in range(1, 5):
                goblin, _, _ = goblin_da_caverna_ficha(nivel)
                goblins.append(goblin)

            venceu_tudo = True
            indice = 1
            for goblin in goblins:
                print(f"\nNível {indice}: {goblin['nome']}")
                if goblin["nome"] == "Rei Goblin":
                    print(
                        "Usando uma coroa feita de pedras e barro, uma capa feita "
                        "de folhas rasgadas e sua pele verde-avermelhada..."
                    )
                    mostrar_mapa("rei_goblin.jpg", "Rei Goblin")
                if not batalha_generica(ficha, goblin):
                    venceu_tudo = False
                    break
                if indice < 4:
                    ficha["vida_atual"] += 15
                    if ficha["vida_atual"] > ficha["vida_max"]:
                        ficha["vida_atual"] = ficha["vida_max"]
                    print("\nVocê respira fundo e recupera 15 pontos de vida.")
                indice += 1

            if venceu_tudo:
                chaves["vencer_rei_goblin"] = True
                print("\nVocê venceu o Rei Goblin.")
        elif escolha == "4":
            limpa_tela()
            chaves = ficha["chaves"]
            if not chaves["pocao_fogo"]:
                limpa_tela()
                print(f"\n{nome}, existe uma enorme parede de gelo bloqueando seu caminho.")
                print("Você não consegue continuar até encontrar uma forma de derretê-la.")
                input("\nCONTINUAR?")
            else:
                print(f"\n{nome}, você tem o que procurava para seguir seu caminho.")
                print("Arremessa a Poção do Fogo na parede congelada.")
                print("Em questão de segundos, o caminho fica livre.")
                input("\nCONTINUAR?")
                chaves["pocao_fogo"] = False
                tocar_musica("Background Sound - FrostHell.mp3")
                if explorar_frosthell(nome, ficha):
                    parar_musica()
                    return True
                tocar_musica("Background Sound - Floresta Sombria.mp3")
        elif escolha == "m":
            mostrar_mapa(
                MAPA_FLORESTA,
                "Mapa da Floresta Sombria"
            )
        elif escolha == "s":
            parar_musica()
            return True
        else:
            print("Opção inválida.")
