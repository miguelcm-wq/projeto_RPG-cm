from util import limpa_tela, mostrar_texto_devagar
from guerreiro import guerreiro_ficha, mostrar_guerreiro
from arqueiro import arqueiro_ficha, mostrar_arqueiro
from assassino import assassino_ficha, mostrar_assassino
from mago import mago_ficha, mostrar_mago
from mapa import mostrar_mapa
from mapa_felltharia import explorar_felltharia
from audio import tocar_musica, parar_musica, tocar_som, parar_som


def mostrar_logo_com_som():
    tocar_som("Efeito Sonoro - Intro.mp3")
    try:
        mostrar_mapa("Spectrum Gelidum.jpg", "Spectrum Gelidum")
    finally:
        parar_som()


def iniciar_historia(classe, ficha):
    ficha["classe"] = classe
    nome = input("Qual é o nome do personagem? ").strip()
    while not nome:
        print("O nome do personagem não pode ficar vazio.")
        nome = input("Qual é o nome do personagem? ").strip()

    ficha["nome"] = nome
    ficha["moedas"] = 0
    ficha["xp"] = 0
    ficha["pocao_cura"] = 0
    if classe == "Guerreiro":
        ficha["dano"] = 15
    elif classe == "Arqueiro":
        ficha["dano"] = 16
    elif classe == "Assassino":
        ficha["dano"] = 17
    elif classe == "Mago":
        ficha["dano"] = 18
    else:
        raise ValueError("Classe inválida.")
    ficha["base_vida_max"] = ficha["vida_max"]
    ficha["bonus_esquiva"] = 0
    ficha["bonus_defesa"] = 0
    ficha["bonus_vida"] = 0
    ficha["bonus_congelamento"] = 0
    ficha["estoque_pocoes"] = {
        "cura": 15,
        "esquiva": 3,
        "vida": 3,
        "defesa": 2,
        "congelamento": 1,
        "magia": 1,
    }
    ficha["chaves"] = {
        "chave_vampira": False,
        "derrotar_vampira": False,
        "chave_casa_bruxa": False,
        "torre_vigia": False,
        "ir_guilda": False,
        "vencer_rei_goblin": False,
        "pocao_fogo": False,
        "chave_ossos_gelados": False,
        "recompensa_vampira_recebida": False,
    }
    ficha["fantasmas_derrotados"] = 0
    ficha["comprou_arma_felltharia"] = False
    ficha["comprou_defesa_felltharia"] = False
    ficha["comprou_arma_frosthell"] = False
    ficha["comprou_defesa_frosthell"] = False

    print("\nA logo será aberta em uma janela. Feche essa janela para continuar.")
    mostrar_logo_com_som()

    limpa_tela()

    if classe == "Guerreiro":
        texto = f"""{nome}, você cresceu entre a dor e o sofrimento. Seus pais se foram cedo enquanto batalhavam,
e você, guerreiro, decidiu seguir o mesmo destino: guardar o legado.
Você cresceu e se tornou um dos guerreiros mais experientes de todos.

Durante sua vida, você ouviu muito sobre o Rei Caveira Gélido. Segundo a lenda, ele é um morto-vivo
feito de esqueletos que ressurgiu do gelo após o rei atual tentar acabar com a ditadura que ele impunha
sobre Felltharia. Dizem que Felltharia renasceu, mas que o Rei Caveira Gélido criou seu próprio império
em uma cidade congelada pelo medo.

Hoje, o rei chamou você e explicou que a lenda é verdade: o Rei Caveira Gélido existe.
Segundo ele, você é a única pessoa em quem ele confia para esta missão.

A missão está na Guilda de Felltharia. A Guilda é um lugar onde aventureiros escolhem missões e recebem
uma recompensa por concluí-las. O rei encara você:

— Eu confio em você. Vá para a Guilda quando estiver pronto e derrote o ditador.
Mate o Rei Caveira Gélido.

Os guardas o levam para fora do castelo. Agora você tem uma missão que vale a pena.
{nome}, você está em Felltharia."""

    elif classe == "Arqueiro":
        texto = f"""{nome}, você é um cidadão de bem e cresceu ao lado de sua família.
Durante a ditadura de Felltharia, o rei George atacou os seus e tirou a vida de sua esposa e de sua filha.

Um novo rei surgiu após um golpe contra a ditadura, e Felltharia passou a viver sob uma monarquia.
Mesmo assim, você não esqueceu o passado. As lendas afirmam que o antigo rei continua vivo
na forma do Rei Caveira Gélido e governa um reino congelado.

Você sempre foi bom com arco e flecha. Agora, busca vingança contra ele.
Vá à Guilda, aceite a missão do Rei Caveira Gélido e destrua a sua ditadura.

Arqueiro, você está em Felltharia."""

    elif classe == "Assassino":
        texto = f"""{nome}, sua história é diferente das outras. Enquanto a história dos demais
é repleta de lealdade e coragem, a sua tem uma única palavra: sobrevivência.

Você cresceu entre as sombras, criado por um tio que lhe ensinou tudo o que era necessário
para não ser visto: ser furtivo, vestir-se sem chamar atenção e fazer alguém desaparecer
sem deixar rastros. Você faz parte do grupo de assassinos Creed, brutal e silencioso.
Participar desse grupo é uma honra para sua família.

Você sempre quis explorar mais o mundo, sair de Felltharia — sua cidade natal —
e agora surgiu uma oportunidade perfeita. Os Creeds comentam que a Guilda da cidade
possui uma missão para matar o Rei Caveira Gélido.

Guilda é um espaço onde aventureiros escolhem missões e recebem uma recompensa ao completá-las.
Pelo que você sabe, esse esqueleto vivo ameaça a monarquia do rei de Felltharia,
por isso a missão está disponível para quem estiver disposto a enfrentá-lo.
Qualquer pessoa pode aceitá-la, incluindo você.

{nome}, você precisa passar pela Guilda e então estará livre para aceitar a missão,
conseguir o reconhecimento que tanto sonhou e talvez explorar outros reinos.
Assassino, você está em Felltharia."""

    elif classe == "Mago":
        texto = f"""{nome}, você cresceu cercado por pessoas mágicas.
Sua família é composta por feiticeiros, e o seu talento sempre foi motivo de orgulho.

Um reino atacou sua terra e aprisionou você no castelo de Felltharia.
Hoje, Felltharia vive sob uma monarquia criada após um golpe contra a antiga ditadura.
Você treinou suas magias e está preparado para se vingar do Rei Caveira Gélido.

A lenda afirma que ele continua vivo e criou uma ditadura em um reino de gelo.
Vá à Guilda, aceite a missão e destrua o seu domínio.

Mago, você está em Felltharia."""

    else:
        raise ValueError("Classe inválida.")

    tocar_musica("Background Sound - História dos Personagens.mp3")
    try:
        mostrar_texto_devagar(texto)
        input("\nCONTINUAR?")
    finally:
        parar_musica()

    explorar_felltharia(nome, classe, ficha)


while(True):
    limpa_tela()
    print('=' * 30)
    print('SPECTRUM GELIDUM RPG'.center(30))
    print('=' * 30)
    print('\n=== ESCOLHA SEU PERSONAGEM ===')
    print('\n[1] Guerreiro')
    print('[2] Arqueiro')
    print('[3] Assassino')
    print('[4] Mago')
    escolha_de_personagem = input('Digite: ').strip()


    if escolha_de_personagem == "1":
        limpa_tela()
        mostrar_guerreiro(guerreiro_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Guerreiro?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_guerreiro = input('Digite: ').strip()

            if certeza_de_guerreiro == "1":
                limpa_tela()
                iniciar_historia("Guerreiro", guerreiro_ficha)
                break

            elif certeza_de_guerreiro == "2":
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if certeza_de_guerreiro == "1":
            break


    elif escolha_de_personagem == "2":
        limpa_tela()
        mostrar_arqueiro(arqueiro_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Arqueiro?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_arqueiro = input('Digite: ').strip()

            if certeza_de_arqueiro == "1":
                limpa_tela()
                iniciar_historia("Arqueiro", arqueiro_ficha)
                break

            elif certeza_de_arqueiro == "2":
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if certeza_de_arqueiro == "1":
            break


    elif escolha_de_personagem == "3":
        limpa_tela()
        mostrar_assassino(assassino_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Assassino?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_assassino = input('Digite: ').strip()

            if certeza_de_assassino == "1":
                limpa_tela()
                iniciar_historia("Assassino", assassino_ficha)
                break

            elif certeza_de_assassino == "2":
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if certeza_de_assassino == "1":
            break


    elif escolha_de_personagem == "4":
        limpa_tela()
        mostrar_mago(mago_ficha)
        while(True):
            print('\nVocê quer mesmo jogar de Mago?')
            print('[1] Sim')
            print('[2] Não')
            certeza_de_mago = input('Digite: ').strip()

            if certeza_de_mago == "1":
                limpa_tela()
                iniciar_historia("Mago", mago_ficha)
                break

            elif certeza_de_mago == "2":
                break

            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

        if certeza_de_mago == "1":
            break


    else:
        print('\nAlgo deu errado!')
        print('Tente novamente')
