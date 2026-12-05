from batalha import batalha_goblin_nv1, batalha_goblin_nv2, batalha_goblin_nv3, batalha_goblin_nv4
from personagem import personagem_ficha
from util import limpa_tela

def batalha_caverna_goblin(personagem_ficha):
    venceu_nv_goblin = 0
    while(True):
        if (venceu_nv_goblin == 0):
            venceu_nv_goblin = batalha_goblin_nv1(personagem_ficha)
            if (venceu_nv_goblin == 1):
                pass
            else:
                break

        elif (venceu_nv_goblin == 1):
            limpa_tela()
            print('Próxima batlha?')
            print('[1] Sim')
            print('[2] Não')
            proxima_batalha = input('Digite: ')
            if (proxima_batalha == '1'):
                pass
            elif (proxima_batalha == '2'):
                break
            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

            venceu_nv_goblin = batalha_goblin_nv2(personagem_ficha)
            if (venceu_nv_goblin == 2):
                pass
            else:
                break

        elif (venceu_nv_goblin == 2):
            limpa_tela()
            print('Próxima batlha?')
            print('[1] Sim')
            print('[2] Não')
            proxima_batalha = input('Digite: ')
            if (proxima_batalha == '1'):
                pass
            elif (proxima_batalha == '2'):
                break
            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

            venceu_nv_goblin = batalha_goblin_nv3(personagem_ficha)
            if (venceu_nv_goblin == 3):
                pass
            else:
                break

        elif (venceu_nv_goblin == 3):
            limpa_tela()
            print('Próxima batlha?')
            print('[1] Sim')
            print('[2] Não')
            proxima_batalha = input('Digite: ')
            if (proxima_batalha == '1'):
                pass
            elif (proxima_batalha == '2'):
                break
            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

            venceu_nv_goblin = batalha_goblin_nv4(personagem_ficha)
            if (venceu_nv_goblin == 4):
                pass
            else:
                break
            
        else:
            limpa_tela()
            print('Você já venceu todos desse lugar')
            input('\nVOLTAR?')
            break