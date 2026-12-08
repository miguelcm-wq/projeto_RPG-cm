import time
import random
from util import limpa_tela, mostrar_texto_devagar
from audio import parar_musica, tocar_musica
from mapa import MAPA_CIDADE, MAPA_FLORESTA, mostrar_mapa
from mapa_floresta_sombria import explorar_floresta
from batalha import batalha_vampira, recuperar_no_hotel


def mostrar_status(personagem):
    print("\n=== STATUS ATUAL ===")
    print(f'Nome: {personagem["nome"]}')
    print(f'Vida: {personagem["vida_atual"]} / {personagem["vida_max"]}')
    print(f'Ataque: {personagem["ataque"]}')
    print(f'Defesa: {personagem["defesa"]}')
    print(f'Esquiva: {personagem["esquiva"]}')
    print(f'Moedas: {personagem["moedas"]}')


def visitar_hotel(nome, ficha):
    limpa_tela()
    texto = f"""
{nome}, você busca um lugar para descansar.
O hotel parece ser o lugar certo, aconchegante.
A recepcionista olha para você:

– Procurando um lugar para relaxar, senhor? Está no lugar certo.
Oferecemos a melhor cama e o melhor quarto possível.
Tudo isso por apenas 35 moedas por noite. Aceita?
"""
    mostrar_texto_devagar(texto)
    print("\n[1] Sim")
    print("[2] Não")

    decisao = input("Digite: ").strip()
    if decisao == "2":
        print("\nA recepcionista te encara, meio decepcionada:")
        print("– Bom, sem problemas, senhor. Esperamos que nosso serviço tenha te agradado.")
        print("Adeus e volte logo!")
        input("\nCONTINUAR?")
        return

    if decisao != "1":
        print("\nOpção inválida.")
        input("\nCONTINUAR?")
        return

    if ficha["moedas"] < 35:
        print("\nA recepcionista te encara, meio decepcionada:")
        print("– Senhor, suas moedas não são suficientes.")
        print("Me desculpe, mas não posso deixar o senhor descansar por aqui.")
        input("\nCONTINUAR?")
        return

    ficha["moedas"] -= 35
    base_vida = ficha["base_vida_max"]
    ficha["vida_max"] = base_vida
    ficha["vida_atual"] = base_vida
    print("\nA recepcionista te encara, alegre:")
    print("– Ótimo, temos um serviço que você não irá se arrepender.")
    print(f"\n{nome}, você dorme a noite como um anjo.")
    mostrar_status(ficha)
    input("\nCONTINUAR?")


def visitar_torre_do_mago(nome, classe, ficha):
    limpa_tela()
    estoque = ficha["estoque_pocoes"]
    itens = {
        "cura": ("Poção da Cura", 30, "Recupera de 4 a 25 de vida"),
        "esquiva": ("Poção da Esquiva Temporária", 50, "Aumenta a esquiva de 3 a 8"),
        "vida": ("Poção da Vida Temporária", 70, "Aumenta vida máxima e atual de 5 a 35"),
        "defesa": ("Poção de Defesa Temporária", 80, "Aumenta a defesa de 3 a 14"),
        "congelamento": ("Poção de Congelamento Temporário", 100, "Congela o inimigo por uma rodada"),
        "magia": ("Poção da Magia de Dano", 28, "Aumenta permanentemente o dano em 7 e o ataque em 4"),
    }

    if classe == "Mago":
        texto = f"""
{nome} entra na Torre do Mago.
Merlin, o mago responsável pela loja de poções, recebe você com um sorriso.
Você pode comprar até três poções disponíveis hoje."""
        mostrar_texto_devagar(texto)
        lista_de_pocoes = [
            "cura",
            "esquiva",
            "vida",
            "defesa",
            "congelamento",
            "magia",
        ]
        disponiveis = random.sample(lista_de_pocoes, 3)
    else:
        texto = f"""
{nome} tenta entrar na torre, mas Merlin permite a compra apenas das poções
de cura e de defesa temporária.
"""
        mostrar_texto_devagar(texto)
        disponiveis = ["cura", "defesa"]

    while True:
        print("\n=== MERLIN, O MAGO ===")
        print(f"Moedas: {ficha['moedas']}")
        indice = 1
        for item in disponiveis:
            nome_item, preco, descricao = itens[item]
            print(f"[{indice}] {nome_item} - {preco} moedas - estoque x{estoque[item]}")
            print(f"    {descricao}")
            indice += 1
        print("[0] Sair")

        escolha = input("Escolha uma poção: ").strip()
        if escolha == "0":
            break
        if escolha == "1":
            indice = 0
        elif escolha == "2":
            indice = 1
        elif escolha == "3" and classe == "Mago":
            indice = 2
        else:
            print("Opção inválida.")
            continue

        item = disponiveis[indice]
        nome_item, preco, _ = itens[item]
        if estoque[item] <= 0:
            print("\nEsta poção está fora de estoque.")
            input("\nCONTINUAR?")
            continue
        if ficha["moedas"] < preco:
            print("\nVocê não possui moedas suficientes.")
            input("\nCONTINUAR?")
            continue

        ficha["moedas"] -= preco
        estoque[item] -= 1
        if item == "cura":
            ficha["pocao_cura"] += 1
            print(f"\nVocê comprou uma Poção da Cura. Você tem {ficha['pocao_cura']}.")
        elif item == "esquiva":
            ficha["bonus_esquiva"] += random.randint(3, 8)
            print("\nA poção aumentará sua esquiva na próxima batalha.")
        elif item == "vida":
            aumento = random.randint(5, 35)
            ficha["bonus_vida"] += aumento
            print(f"\nSua vida máxima e atual aumentarão em {aumento} na próxima batalha.")
        elif item == "defesa":
            ficha["bonus_defesa"] += random.randint(3, 14)
            print("\nA poção aumentará sua defesa na próxima batalha.")
        elif item == "congelamento":
            ficha["bonus_congelamento"] = 1
            print("\nSeu primeiro inimigo da próxima batalha ficará congelado.")
        elif item == "magia":
            ficha["dano"] += 7
            ficha["ataque"] += 4
            print("\nSua magia de dano aumentou permanentemente seu dano em 7 e seu ataque em 4.")

        input("\nCONTINUAR?")


def explorar_felltharia(nome, classe, ficha):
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
            chaves = ficha["chaves"]
            if not chaves["ir_guilda"]:
                limpa_tela()
                print("\nVocê ainda não possui uma missão.")
                print("Antes de seguir para a Floresta Sombria, vá à Guilda.")
                input("\nCONTINUAR?")
                continue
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
            if explorar_floresta(nome, ficha):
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
                
            elif classe == "Arqueiro" or classe == "Mago":
                texto = f"""{nome}, você tenta entrar no castelo. Mas os guardas fecham o seu caminho:
— O rei não fará o diálogo com o povo hoje. Ele está muito ocupado tentando parar a ameaça do Rei Caveira Gélido. Volte outro dia."""
          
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
            chaves = ficha["chaves"]

            if chaves["derrotar_vampira"]:
                texto = f"""
{nome}, você já derrotou a vampira e concluiu uma das missões da Guilda.
Volte à Guilda para receber sua recompensa."""
                mostrar_texto_devagar(texto)
            elif not chaves["chave_vampira"]:
                texto = f"""
Esta é uma casa aparentemente normal. Não aparenta ter nada de interessante,
mas você sente um calafrio.

Intrigado, {nome}, você tenta abrir a porta.
Mas ela está trancada, todas as janelas estão com as cortinas fechadas pelo lado de dentro.
Você não consegue entrar e nem enxergar nada.

Logo decide voltar e deixar essa casa."""
                mostrar_texto_devagar(texto)
            else:
                texto = f"""
Você se aproxima da porta, determinado a concluir a missão passada pelo guarda da torre.
Encaixa a chave e a porta se abre.

A casa é vazia, velha e coberta de mofo. Você continua investigando, mas não encontra nada
de interessante. Uma das portas leva a um porão. Ao descer, você enxerga ELA: a vampira.

Ela é alta, tem dedos alongados, pele pálida e cabelos longos e grisalhos, bagunçados pelo tempo.
Sua roupa está rasgada. Com os dentes afiados, ela morde o próprio braço e suga o sangue,
deixando o corpo magro e seco.

Quando a vampira olha para você, enxerga apenas uma coisa: comida."""
                mostrar_texto_devagar(texto)
                input("\nCONTINUAR?")
                mostrar_mapa("vampira.jpeg", "A Vampira")

                if batalha_vampira(ficha):
                    chaves["derrotar_vampira"] = True
                    texto = f"""
{nome}, você derrotou a vampira e concluiu uma das missões da Guilda!
Volte à Guilda para receber sua recompensa."""
                    mostrar_texto_devagar(texto)
                    mostrar_mapa(MAPA_CIDADE, "Mapa de Felltharia")

            input("\nCONTINUAR?")

        elif escolha == "3":
            limpa_tela()
            visitar_hotel(nome, ficha)

        elif escolha == "4":
            limpa_tela()
            visitar_torre_do_mago(nome, classe, ficha)

        elif escolha == "5":
            limpa_tela()
            print(f"{nome}, Seu Zé olha animado para o seu estoque.")
            print(f"Moedas: {ficha['moedas']}")

            if classe == "Guerreiro":
                print("[1] Espada de Madeira Afiada - 45 moedas - +4 dano e +3 ataque")
                print("[2] Escudo Simples - 30 moedas - +3 esquiva")
                print("[0] Sair")
                opcao = input("Escolha: ").strip()

                if opcao == "1":
                    if ficha["comprou_arma_felltharia"]:
                        print("\nVocê já comprou essa arma.")
                    elif ficha["moedas"] >= 45:
                        ficha["moedas"] -= 45
                        ficha["dano"] += 4
                        ficha["ataque"] += 3
                        ficha["comprou_arma_felltharia"] = True
                        print("\nVocê comprou a Espada de Madeira Afiada.")
                    else:
                        print("\nVocê não possui moedas suficientes.")
                elif opcao == "2":
                    if ficha["comprou_defesa_felltharia"]:
                        print("\nVocê já comprou esse escudo.")
                    elif ficha["moedas"] >= 30:
                        ficha["moedas"] -= 30
                        ficha["esquiva"] += 3
                        ficha["comprou_defesa_felltharia"] = True
                        print("\nVocê comprou o Escudo Simples.")
                    else:
                        print("\nVocê não possui moedas suficientes.")
                elif opcao != "0":
                    print("\nOpção inválida.")
                print("– Desculpe, senhor! O resto está fora de estoque.")

            elif classe == "Arqueiro":
                print("[1] Arco de Galhos e Folhas - 25 moedas - +4 dano e +3 ataque")
                print("[2] Revestimento Folhado - 40 moedas - +4 defesa e +2 esquiva")
                print("[0] Sair")
                opcao = input("Escolha: ").strip()

                if opcao == "1":
                    if ficha["comprou_arma_felltharia"]:
                        print("\nVocê já comprou essa arma.")
                    elif ficha["moedas"] >= 25:
                        ficha["moedas"] -= 25
                        ficha["dano"] += 4
                        ficha["ataque"] += 3
                        ficha["comprou_arma_felltharia"] = True
                        print("\nVocê comprou o Arco de Galhos e Folhas.")
                    else:
                        print("\nVocê não possui moedas suficientes.")
                elif opcao == "2":
                    if ficha["comprou_defesa_felltharia"]:
                        print("\nVocê já comprou esse equipamento.")
                    elif ficha["moedas"] >= 40:
                        ficha["moedas"] -= 40
                        ficha["defesa"] += 4
                        ficha["esquiva"] += 2
                        ficha["comprou_defesa_felltharia"] = True
                        print("\nVocê comprou o Revestimento Folhado.")
                    else:
                        print("\nVocê não possui moedas suficientes.")
                elif opcao != "0":
                    print("\nOpção inválida.")
                print("– Desculpe, senhor! O resto está fora de estoque.")

            elif classe == "Assassino":
                print("[1] Adaga Pontiaguda Simples - 30 moedas - +4 dano e +4 ataque")
                print("[0] Sair")
                opcao = input("Escolha: ").strip()

                if opcao == "1":
                    if ficha["comprou_arma_felltharia"]:
                        print("\nVocê já comprou essa arma.")
                    elif ficha["moedas"] >= 30:
                        ficha["moedas"] -= 30
                        ficha["dano"] += 4
                        ficha["ataque"] += 4
                        ficha["comprou_arma_felltharia"] = True
                        print("\nVocê comprou a Adaga Pontiaguda Simples.")
                    else:
                        print("\nVocê não possui moedas suficientes.")
                elif opcao != "0":
                    print("\nOpção inválida.")
                print("– Desculpe, senhor! O resto está fora de estoque.")

            elif classe == "Mago":
                print("– Desculpe, senhor! Não temos nada útil para um mago.")
                print("Já tentou ir à Torre do Mago?")
            else:
                print("Classe inválida.")
            input("\nCONTINUAR?")

        elif escolha == "6":
            limpa_tela()
            chaves = ficha["chaves"]

            if not chaves["ir_guilda"]:
                texto = f"""
Uma aventureira cuida da Guilda e olha para você:
– Olá, aventureiro! Buscas algo interessante para fazer?
Você a interrompe e diz que veio pela missão do Rei Caveira Gélido.

Ela te encara com frieza:
– É isso que procuras? A morte? Se concluir essa missão, você será muito reconhecido
por toda Felltharia e ganhará muito dinheiro. Esta é a missão mais perigosa, conhecida
como missão suicida. Boa sorte. Siga para fora de Felltharia.
"""
                mostrar_texto_devagar(texto)
                chaves["ir_guilda"] = True
            elif chaves["torre_vigia"] and not chaves["derrotar_vampira"]:
                texto = f"""
Você chega à Guilda e já diz seu objetivo:
recebeu uma missão do guarda da torre de vigia.

A aventureira lhe entrega a chave da casa da vampira:
– A casa está no centro da cidade. Derrote a vampira e eu lhe darei 65 moedas.
"""
                mostrar_texto_devagar(texto)
                chaves["chave_vampira"] = True
            elif chaves["derrotar_vampira"] and not chaves["chave_casa_bruxa"]:
                texto = f"""
– Você conseguiu, parabéns! Sua recompensa é de 65 moedas de ouro.
"""
                mostrar_texto_devagar(texto)
                if not chaves["recompensa_vampira_recebida"]:
                    ficha["moedas"] += 65
                    chaves["recompensa_vampira_recebida"] = True

                print(
                    "\n– E também, na Floresta Sombria existe a casa abandonada de uma bruxa."
                    "\nTalvez ela tenha algo que ajude você. Pegue esta chave."
                )
                chaves["chave_casa_bruxa"] = True
            else:
                print("\nA aventureira da Guilda: ")
                print("– Continue a missão e siga o caminho que leva à Floresta Sombria.")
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