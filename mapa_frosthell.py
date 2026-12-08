import time
import random
from util import limpa_tela, mostrar_texto_devagar
from audio import parar_musica, tocar_musica
from mapa import IMAGEM_CASTELO_CONGELADO, MAPA_FROSTHELL, mostrar_mapa
from batalha import batalha_generica
from oponentes import esqueleto_bartender_ficha, esqueleto_congelado_ficha, fantasma_ficha, rei_caveira_ficha

def explorar_frosthell(nome, ficha):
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
            chaves = ficha["chaves"]
            if not chaves["chave_ossos_gelados"]:
                limpa_tela()
                print("\nVocê fica diante do castelo congelado.")
                print("A porta da frente está fechada e a entrada dos fundos exige uma chave.")
                input("\nCONTINUAR?")
                continue
            texto = f"""
{nome}, você encaixa a Chave de Ossos Gelados e abre a porta. A grande porta vai para trás
e bate com força nas grandes paredes de gelo, e logo todo o seu interior é revelado.
Existem grandes colunas feitas de gelo com ossos entrelaçados e congelados.
Todo o castelo é feito desse gelo e de ossos juntos e mesclados, e tudo o que você
vê parece mentira. O corredor está cercado por muitos guardas esqueletos, e lá no centro
está o que você buscava desde o começo: o Rei Caveira Gelado, sentado em seu trono,
esperando por você.
"""
            tocar_musica("Background Sound - Catelo Congelado.mp3")
            pulou_dialogo = mostrar_texto_devagar(texto, intervalo=0.08)
            if not pulou_dialogo:
                time.sleep(5)

            mostrar_mapa(
                IMAGEM_CASTELO_CONGELADO,
                "Castelo Congelado"
            )

            rei, _, _ = rei_caveira_ficha()
            tocar_musica("Batalha - Rei Caveira.mp3")
            venceu_rei = batalha_generica(ficha, rei)
            tocar_musica("Background Sound - FrostHell.mp3")
            if venceu_rei:
                tocar_musica("Background Sound - Epílogo.mp3")
                classe = ficha["classe"]
                limpa_tela()
                if classe == "Guerreiro":
                    print(f"{nome}, você cumpriu a missão do rei. O legado de seus pais finalmente encontrou paz.")
                elif classe == "Arqueiro":
                    print(f"{nome}, a vingança pela sua família foi realizada. Felltharia está livre da tirania.")
                elif classe == "Assassino":
                    print(f"{nome}, você conquistou o reconhecimento dos Creeds e encerrou o contrato mais perigoso de sua vida.")
                else:
                    print(f"{nome}, você derrotou a força que corrompia o reino e voltou para casa.")
                input("\nFim da aventura?")
                parar_musica()
                return True
        elif escolha == "2":
            limpa_tela()
            print(f"\n{nome}, esqueletos congelados te cercam pela janela da taverna.")
            print("Entre eles, está o bartender esqueleto com a chave de ossos.")
            print("[1] Entrar na taverna")
            print("[2] Voltar para agora")
            escolha_taverna = input("Escolha: ").strip()
            if escolha_taverna == "2":
                print(f"\n{nome}, você ainda não se sente pronto para essa luta.")
            elif escolha_taverna == "1":
                esqueletos = []
                for nivel in range(1, 7):
                    esqueleto, _, _ = esqueleto_congelado_ficha(nivel)
                    esqueletos.append(esqueleto)

                venceu_tudo = True
                for esqueleto in esqueletos:
                    if not batalha_generica(ficha, esqueleto):
                        venceu_tudo = False
                        break
                    ficha["vida_atual"] += 30
                    if ficha["vida_atual"] > ficha["vida_max"]:
                        ficha["vida_atual"] = ficha["vida_max"]
                    print("\nVocê recupera 30 pontos de vida antes do próximo inimigo.")

                if venceu_tudo:
                    print(
                        f"\n{nome}, o último esqueleto se aproxima."
                        "\nEle é alto, usa um colete de couro e segura uma taça"
                        "\nque se transforma em uma espada de gelo."
                    )
                    mostrar_mapa("esqueleto_bartender.jpg", "Esqueleto Bartender")
                    bartender, _, _ = esqueleto_bartender_ficha()
                    if batalha_generica(ficha, bartender):
                        ficha["chaves"]["chave_ossos_gelados"] = True
                        print("\nVocê venceu o bartender e recebeu a Chave de Ossos Gelados!")
            else:
                print("\nOpção inválida.")
            input("\nCONTINUAR?")
        elif escolha == "3":
            limpa_tela()
            print(f"\n{nome}, você encontra vendedores fugitivos em um esconderijo.")
            print(f"Moedas: {ficha['moedas']}")

            if ficha["classe"] == "Guerreiro":
                print("[1] Espada de Gelo - 220 moedas - +8 dano e +2 ataque")
                print("[2] Escudo de Cristal - 190 moedas - +5 defesa e +2 esquiva")
            elif ficha["classe"] == "Arqueiro":
                print("[1] Arco de Gelo - 210 moedas - +8 dano e +2 ataque")
                print("[2] Casaco de Pele - 180 moedas - +4 defesa e +3 esquiva")
            elif ficha["classe"] == "Assassino":
                print("[1] Adagas Congeladas - 220 moedas - +8 dano e +3 ataque")
                print("[2] Manto das Sombras - 185 moedas - +3 defesa e +4 esquiva")
            else:
                print("[1] Cajado de Cristal - 210 moedas - +8 dano e +2 ataque")
                print("[2] Manto do Feiticeiro - 180 moedas - +4 defesa e +3 esquiva")

            print("[3] Poção de Sangue Congelado - 100 moedas - recupera até 40 de vida")
            print("[4] Poção de Vigor da Bruxa - 120 moedas - aumenta vida máxima em 20")
            print("[5] Poção de Pele Gélida - 110 moedas - +6 defesa na próxima batalha")
            print("[6] Poção de Passo Nebuloso - 110 moedas - +6 esquiva na próxima batalha")
            print("[0] Sair")
            opcao = input("Escolha: ").strip()

            if opcao == "1":
                if ficha["comprou_arma_frosthell"]:
                    print("\nVocê já comprou essa arma.")
                else:
                    if ficha["classe"] == "Guerreiro" or ficha["classe"] == "Assassino":
                        preco = 220
                    else:
                        preco = 210

                    if ficha["moedas"] < preco:
                        print("\nVocê não possui moedas suficientes.")
                    else:
                        ficha["moedas"] -= preco
                        ficha["comprou_arma_frosthell"] = True
                        if ficha["classe"] == "Guerreiro":
                            ficha["dano"] += 8
                            ficha["ataque"] += 2
                            print("\nVocê comprou a Espada de Gelo.")
                        elif ficha["classe"] == "Arqueiro":
                            ficha["dano"] += 8
                            ficha["ataque"] += 2
                            print("\nVocê comprou o Arco de Gelo.")
                        elif ficha["classe"] == "Assassino":
                            ficha["dano"] += 8
                            ficha["ataque"] += 3
                            print("\nVocê comprou as Adagas Congeladas.")
                        else:
                            ficha["dano"] += 8
                            ficha["ataque"] += 2
                            print("\nVocê comprou o Cajado de Cristal.")

            elif opcao == "2":
                if ficha["comprou_defesa_frosthell"]:
                    print("\nVocê já comprou esse equipamento.")
                else:
                    if ficha["classe"] == "Guerreiro":
                        preco = 190
                    elif ficha["classe"] == "Assassino":
                        preco = 185
                    else:
                        preco = 180

                    if ficha["moedas"] < preco:
                        print("\nVocê não possui moedas suficientes.")
                    else:
                        ficha["moedas"] -= preco
                        ficha["comprou_defesa_frosthell"] = True
                        if ficha["classe"] == "Guerreiro":
                            ficha["defesa"] += 5
                            ficha["esquiva"] += 2
                            print("\nVocê comprou o Escudo de Cristal.")
                        elif ficha["classe"] == "Arqueiro":
                            ficha["defesa"] += 4
                            ficha["esquiva"] += 3
                            print("\nVocê comprou o Casaco de Pele.")
                        elif ficha["classe"] == "Assassino":
                            ficha["defesa"] += 3
                            ficha["esquiva"] += 4
                            print("\nVocê comprou o Manto das Sombras.")
                        else:
                            ficha["defesa"] += 4
                            ficha["esquiva"] += 3
                            print("\nVocê comprou o Manto do Feiticeiro.")

            elif opcao == "3":
                if ficha["moedas"] < 100:
                    print("\nVocê não possui moedas suficientes.")
                else:
                    ficha["moedas"] -= 100
                    ficha["vida_atual"] += 40
                    if ficha["vida_atual"] > ficha["vida_max"]:
                        ficha["vida_atual"] = ficha["vida_max"]
                    print("\nVocê usou a Poção de Sangue Congelado.")
            elif opcao == "4":
                if ficha["moedas"] < 120:
                    print("\nVocê não possui moedas suficientes.")
                else:
                    ficha["moedas"] -= 120
                    ficha["vida_max"] += 20
                    ficha["vida_atual"] += 20
                    ficha["base_vida_max"] += 20
                    print("\nSua vida máxima aumentou em 20.")
            elif opcao == "5":
                if ficha["moedas"] < 110:
                    print("\nVocê não possui moedas suficientes.")
                else:
                    ficha["moedas"] -= 110
                    ficha["bonus_defesa"] += 6
                    print("\nSua defesa aumentará na próxima batalha.")
            elif opcao == "6":
                if ficha["moedas"] < 110:
                    print("\nVocê não possui moedas suficientes.")
                else:
                    ficha["moedas"] -= 110
                    ficha["bonus_esquiva"] += 6
                    print("\nSua esquiva aumentará na próxima batalha.")
            elif opcao != "0":
                print("\nOpção inválida.")
            input("\nCONTINUAR?")
        elif escolha == "4":
            limpa_tela()
            print(f"\n{nome}, este lugar dá arrepios.")
            print("Uma névoa verde sobe de um poço conectado ao submundo.")
            print("O poço é um lugar para ganhar experiência contra fantasmas.")
            print("Eles aparecerão um por vez.")
            input("\nCONTINUAR?")

            mortos = ficha["fantasmas_derrotados"]
            if mortos >= 150:
                print(
                    "\nOs fantasmas ao redor se multiplicam e procuram vingança."
                    "\nUm deles entra em seu corpo."
                    "\nSem controle, você se aproxima do poço e se joga dentro dele."
                    "\nVocê desmaia e morre."
                )
                parar_musica()
                return True

            tipos = []
            fantasma, _, _ = fantasma_ficha("palido")
            tipos.append(fantasma)
            fantasma, _, _ = fantasma_ficha("nevoa")
            tipos.append(fantasma)
            fantasma, _, _ = fantasma_ficha("abismo")
            tipos.append(fantasma)
            fantasma = random.choice(tipos)
            if batalha_generica(ficha, fantasma):
                ficha["fantasmas_derrotados"] += 1
                if ficha["fantasmas_derrotados"] == 150:
                    print(
                        "\nOs fantasmas ao redor se multiplicam e buscam vingança."
                        "\nUm deles se aproxima e você inala a fumaça que o envolve."
                        "\nSem controlar as próprias ações, você se joga no poço."
                        "\nVocê desmaia durante a queda e morre."
                    )
                    parar_musica()
                    input("\nCONTINUAR?")
                    return True
                print(
                    f"\nFantasmas derrotados: "
                    f"{ficha['fantasmas_derrotados']} / 150"
                )
            input("\nCONTINUAR?")
        elif escolha == "m":
            mostrar_mapa(MAPA_FROSTHELL, "Mapa de FrostHell")
        elif escolha == "s":
            parar_musica()
            return True
        else:
            print("Opção inválida.")