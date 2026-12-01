import time
from util import limpa_tela, mostrar_texto_devagar
from audio import parar_musica, tocar_musica
from mapa import MAPA_CIDADE, MAPA_FLORESTA, mostrar_mapa
from mapa_floresta_sombria import explorar_floresta


def explorar_felltharia(nome, classe):
    if input("Deseja ver o mapa de Felltharia? (s/n): ").lower() == "s":
        mostrar_mapa(
            MAPA_CIDADE,
            "Mapa de Felltharia",
            "Background Sound - Felltharia.mp3"
        )

    while True:
        limpa_tela()
        print('=' * 30)
        print('FELLTHARIA'.center(30))
        print('=' * 30)
        print("[0] Saída - ir para a Floresta")
        print("[1] Castelo")
        print("[2] Casa Comum")
        print("[3] Hotel")
        print("[4] Torre do Mago")
        print("[5] Loja")
        print("[6] Guilda")
        print("[m] Ver mapa")
        print("[s] Sair")

        escolha = input("Escolha um lugar: ").lower()

        if escolha == "0":
            texto = f"""
[0] - Saída para a Floresta

Você, {nome}, finalmente tem um objetivo verdadeiro.
Depois de ir à Guilda, finalmente tem uma missão. É a mais difícil, mas nada te impede de fazer isso - de matar o Rei Caveira.
Você segue o caminho, e entra na Floresta Sombria..
"""
            mostrar_texto_devagar(texto)
            time.sleep(1)
            mostrar_mapa(
                MAPA_FLORESTA,
                "Mapa da Floresta Sombria",
                "Background Sound - Floresta Sombria.mp3"
            )
            if explorar_floresta(nome):
                parar_musica()
                break
            tocar_musica("Background Sound - Felltharia.mp3")

        elif escolha == "1":
            limpa_tela()
            if classe == "Guerreiro":
                texto = f"""{nome}, você anda pelo corredor principal do castelo. Os guardas do rei se curvam enquanto você passa pelo lugar.
Os guardas abrem a porta do rei, e você entra na sala dele:
— Ó guerreiro, matastes aquele vírus? Aquele que busca acabar com meu reinado?
— Ainda não, meu rei. Estou na busca!
— O que fazes aqui? Meu reinado está nas suas mãos! Mexa-se, guerreiro!
Com o comando do rei, os guardas te agarram e te levam para fora do castelo."""
                
            elif classe in ("Arqueiro", "Mago"):
                texto = f"""{nome}, você tenta entrar no castelo. Mas os guardas fecham o seu caminho:
— O rei não fará o diálogo com o povo hoje, ele está muito ocupado tentando parar a ameaça do Rei Caveira Gélida. Volte outro dia."""
          
            elif classe == "Assassino":
                texto = f"""{nome}, você sabe que não deveria estar aí. Tem um contrato de sigilo com o rei, e tem um trabalho para fazer. Você está na frente do castelo, e ao olhar para cima vê o rei, te encarando. Ele sabe que você está aí.
Você sente uma sensação ruim. Por que quebrar o contrato, já que você será recompensado por isso?
{nome}, você decide sair desse lugar, antes que algo pior aconteça."""
           
            else:
                raise ValueError(f"Classe inválida: {classe}")

            mostrar_texto_devagar(texto)
            input("\nCONTINUAR?")

        elif escolha == "2":
            limpa_tela()
            print("\nCasa Comum: A residência maior no bairro civil.")
            input("\nCONTINUAR?")

        elif escolha == "3":
            limpa_tela()
            print("\nHotel: O prédio grande de dois andares no centro da cidade.")
            input("\nCONTINUAR?")

        elif escolha == "4":
            limpa_tela()
            print("\nTorre do Mago: A torre alta com runas brilhantes.")
            input("\nCONTINUAR?")

        elif escolha == "5":
            limpa_tela()
            print("\nLoja: O comércio com toldos listrados.")
            input("\nCONTINUAR?")

        elif escolha == "6":
            limpa_tela()
            print("\nGuilda: O pátio fortificado com área de treino.")
            input("\nCONTINUAR?")

        elif escolha == "m":
            mostrar_mapa(
                MAPA_CIDADE,
                "Mapa de Felltharia",
                "Background Sound - Felltharia.mp3"
            )

        elif escolha == "s":
            parar_musica()
            break
        
        else:
            print("Opção inválida.")