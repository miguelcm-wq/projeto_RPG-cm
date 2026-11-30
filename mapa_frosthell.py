import time
from util import limpa_tela
from audio import parar_musica, tocar_musica
from mapa import IMAGEM_CASTELO_CONGELADO, MAPA_FROSTHELL, mostrar_mapa


def explorar_frosthell(nome):
    mostrar_mapa(
        MAPA_FROSTHELL,
        "Mapa de FrostHell",
        "Background Sound - FrostHell.mp3"
    )

    while True:
        limpa_tela()
        print('=' * 30)
        print('FROSTHELL'.center(30))
        print('=' * 30)
        print("[0] Voltar para a Floresta Sombria")
        print("[1] Castelo Congelado")
        print("[2] Taverna dos Esqueletos")
        print("[3] Esconderijo de Gelo")
        print("[4] Poço dos Mortos")
        print("[m] Ver mapa")
        print("[s] Sair")

        escolha = input("Escolha: ").lower()

        if escolha == "0":
            return False
        elif escolha == "1":
            texto = f"""
{nome}, você encaixa a Chave de Ossos Gelados e abre a porta. A grande porta vai para trás
e bate com força nas grandes paredes de gelo, e logo todo o seu interior é revelado.
Existem grandes colunas feitas de gelo com ossos entrelaçados e congelados.
Todo o castelo é feito desse gelo e de ossos juntos e mesclados, e tudo o que você
vê parece mentira. O corredor está cercado por muitos guardas esqueletos, e lá no centro
está o que você buscava desde o começo: o Rei Caveira Gelado, sentado em seu trono,
esperando por você.
"""
            print("\nPressione Enter para pular ou digite L para ver a descrição.")
            escolha = input("Escolha: ").lower()

            if escolha == "l":
                tocar_musica("Background Sound - Catelo Congelado.mp3")
                for letra in texto:
                    print(letra, end="", flush=True)
                    time.sleep(0.08)
                print()
                time.sleep(5)

            mostrar_mapa(
                IMAGEM_CASTELO_CONGELADO,
                "Castelo Congelado",
                "Batalha - Rei Caveira.mp3"
            )
            tocar_musica("Background Sound - FrostHell.mp3")
        elif escolha == "2":
            limpa_tela()
            print("\nTaverna dos Esqueletos")
            input("\nCONTINUAR?")
        elif escolha == "3":
            limpa_tela()
            print("\nEsconderijo de Gelo")
            input("\nCONTINUAR?")
        elif escolha == "4":
            limpa_tela()
            print("\nPoço dos Mortos")
            input("\nCONTINUAR?")
        elif escolha == "m":
            mostrar_mapa(MAPA_FROSTHELL, "Mapa de FrostHell")
        elif escolha == "s":
            parar_musica()
            return True
        else:
            print("Opção inválida.")