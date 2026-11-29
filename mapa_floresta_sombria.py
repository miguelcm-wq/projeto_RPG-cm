from audio import parar_musica, tocar_musica
from mapa import MAPA_FLORESTA, mostrar_mapa, mostrar_mapa_em_segundo_plano
from mapa_frosthell import explorar_frosthell


def explorar_floresta(nome):
    while True:
        print("\nFloresta")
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
            print("\nTorre de Vigia:")
            print("Uma torre abandonada vigia os caminhos da floresta.")
        elif escolha == "2":
            print("\nCasa da Bruxa:")
            print("Uma casa antiga esconde mistérios entre as árvores.")
        elif escolha == "3":
            print("\nCaverna dos Goblins:")
            print("Ruídos ecoam pelas profundezas da caverna.")
        elif escolha == "4":
            print("\nTrilha Congelada:")
            print("Uma trilha coberta de gelo leva ainda mais fundo na floresta.")
            if explorar_frosthell(nome):
                parar_musica()
                return True
            tocar_musica("Background Sound - Floresta Sombria.mp3")
        elif escolha == "m":
            mostrar_mapa_em_segundo_plano(
                MAPA_FLORESTA,
                "Mapa da Floresta Sombria"
            )
        elif escolha == "s":
            parar_musica()
            return True
        else:
            print("Opção inválida.")
