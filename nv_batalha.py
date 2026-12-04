from batalha import batalha_goblin_nv1, batalha_goblin_nv2, batalha_goblin_nv3
from util import limpa_tela
venceu_nv_goblin = 0

def batalha_caverna_goblin():
    while(True):
        if (venceu_nv_goblin == 0):
            batalha_goblin_nv1

        elif (venceu_nv_goblin == 1):
            limpa_tela()
            print('Próxima batlha?')
            print('[1] Sim')
            print('[2] Não')
            proxima_batalha = input('Digite: ')
            if (proxima_batalha == '1'):
                continue
            elif (proxima_batalha == '2'):
                break
            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')

            batalha_goblin_nv2

        elif (venceu_nv_goblin == 2):
            limpa_tela()
            print('Próxima batlha?')
            print('[1] Sim')
            print('[2] Não')
            proxima_batalha = input('Digite: ')
            if (proxima_batalha == '1'):
                continue
            elif (proxima_batalha == '2'):
                break
            else:
                print('\nAlgo deu errado!')
                print('Tente novamente')
            batalha_goblin_nv3
            
        else:
            limpa_tela()
            print('Você já venceu todos desse lugar')
            input('\nVOLTAR?')