from util import limpa_tela
import time
from personagem import personagem_ficha
from guerreiro import guerreiro_ficha, mostrar_guerreiro
from arqueiro import arqueiro_ficha, mostrar_arqueiro
from assassino import assassino_ficha, mostrar_assassino
from mago import mago_ficha, mostrar_mago
from mapa import mostrar_mapa
from mapa_felltharia import explorar_felltharia
from audio import tocar_som, parar_som


def mostrar_logo_com_som():
    tocar_som("Efeito Sonoro - Intro.mp3")
    try:
        mostrar_mapa("Spectrum Gelidum.jpg", "Spectrum Gelidum")
    finally:
        parar_som()


def iniciar_historia(classe, ficha):
    nome = input("Qual é o nome do personagem? ").strip()
    while not nome:
        print("O nome do personagem não pode ficar vazio.")
        nome = input("Qual é o nome do personagem? ").strip()

    ficha["nome"] = nome
    print("\nA logo será aberta em uma janela. Feche essa janela para continuar.")
    mostrar_logo_com_som()

    limpa_tela()
    if classe == "Guerreiro":
        texto = f"""{nome}, você é um grande Guerreiro em uma vila isolada dos mapas,
daqueles que não falham, apenas o melhor do reino. Então, um dia, o Rei chama você até seu castelo.

Rei: Meu grande Guerreiro, o rei esqueleto da cidade amaldiçoada está ameaçando nossas vendas de mercadoria,
isso não pode acontecer! Vá até lá e o derrote com toda a sua bravura!

Guerreiro: Sim, meu rei, destruirei todo aquele reino!"""

    elif classe == "Arqueiro":
        texto = f"""{nome}, você cresceu aprendendo a confiar no próprio arco e a enxergar perigos que outros não percebem.
Quando criaturas sombrias começaram a ameaçar o reino, o Rei convocou você para encontrar a origem da ameaça
e deter o Rei Caveira."""

    elif classe == "Assassino":
        texto = f"""{nome}, você se tornou especialista em agir sem ser visto e em encontrar caminhos onde ninguém mais consegue passar.
Agora, o reino precisa de alguém capaz de se infiltrar na cidade amaldiçoada e acabar com a ameaça do Rei Caveira."""

    elif classe == "Mago":
        texto = f"""{nome}, seus estudos sobre magia revelaram que uma força sombria está se espalhando pela região.
O Rei convoca você para investigar essa ameaça e enfrentar o Rei Caveira antes que sua magia alcance todo o reino."""

    else:
        raise ValueError("Classe inválida.")

    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(0.05)
    print()

    input("\nCONTINUAR?")
    explorar_felltharia(nome)


while(True):
    terminar_jogo = False
    limpa_tela()
    print('=' * 30)
    print('JOGO RPG'.center(30))
    print('=' * 30)
    print('\n=== ESCOLHA SEU PERSONAGEM ===')
    print('\n[1] Guerreiro')
    print('[2] Arqueiro')
    print('[3] Assassino')
    print('[4] Mago')
    escolha_de_personagem = int(input('Digite: '))


    if(escolha_de_personagem == 1):
        limpa_tela()
        mostrar_guerreiro(guerreiro_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Guerreiro?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_guerreiro = int(input('Digite: '))

            if(certeza_de_guerreiro == 1):
                personagem_ficha = guerreiro_ficha
                limpa_tela()
                iniciar_historia("Guerreiro", guerreiro_ficha)

                terminar_jogo = True
                break

            elif(certeza_de_guerreiro == 2):
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if(terminar_jogo == True):
            break
        else:
            pass


    elif(escolha_de_personagem == 2):
        limpa_tela()
        mostrar_arqueiro(arqueiro_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Arqueiro?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_arqueiro = int(input('Digite: '))

            if(certeza_de_arqueiro == 1):
                personagem_ficha = arqueiro_ficha
                limpa_tela()
                iniciar_historia("Arqueiro", arqueiro_ficha)
                terminar_jogo = True
                break

            elif(certeza_de_arqueiro == 2):
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if(terminar_jogo == True):
            break
        else:
            pass


    elif(escolha_de_personagem == 3):
        limpa_tela()
        mostrar_assassino(assassino_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Assassino?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_assassino = int(input('Digite: '))

            if(certeza_de_assassino == 1):
                personagem_ficha = assassino_ficha
                limpa_tela()
                iniciar_historia("Assassino", assassino_ficha)
                terminar_jogo = True
                break

            elif(certeza_de_assassino == 2):
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if(terminar_jogo == True):
            break
        else:
            pass


    elif(escolha_de_personagem == 4):
        limpa_tela()
        mostrar_mago(mago_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Mago?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_mago = int(input('Digite: '))

            if(certeza_de_mago == 1):
                personagem_ficha = mago_ficha
                limpa_tela()
                iniciar_historia("Mago", mago_ficha)
                terminar_jogo = True
                break

            elif(certeza_de_mago == 2):
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if(terminar_jogo == True):
            break
        else:
            pass


    else:
        print('\nAlgo deu errado!')
        print('Tente novamente')
