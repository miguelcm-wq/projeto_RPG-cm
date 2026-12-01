''' Exemplo 1
from batalha import batalha_goblin_nv1
from personagem import personagem_ficha
from guerreiro import guerreiro_ficha
personagem_ficha = guerreiro_ficha

batalha_goblin_nv1(personagem_ficha)
'''

''' Exemplo 2
import random
from personagem import personagem_ficha, mostrar_personagem


def configuracao_nivel():
    combinacao_1 = personagem_ficha["esquiva"] +  2 = personagem_ficha["esquiva"] and personagem_ficha["vida_max"] + 3 = personagem_ficha["vida_max"]
    combinacao_2 = personagem_ficha["esquiva"] +  3 = personagem_ficha["esquiva"] and personagem_ficha["vida_max"] + 2 = personagem_ficha["vida_max"]
    combinacao_3 = personagem_ficha["esquiva"] +  4 = personagem_ficha["esquiva"] and personagem_ficha["vida_max"] + 1 = personagem_ficha["vida_max"]
    combinacao_4 = personagem_ficha["esquiva"] +  2 = personagem_ficha["esquiva"] and personagem_ficha["vida_atual"] + 3 = personagem_ficha["vida_atual"] and personagem_ficha["vida_max"] + 3 = personagem_ficha["vida_max"]
    combinacao_5 = personagem_ficha["esquiva"] +  3 = personagem_ficha["esquiva"] and personagem_ficha["vida_atual"] + 2 = personagem_ficha["vida_atual"] and personagem_ficha["vida_max"] + 2 = personagem_ficha["vida_max"]
    combinacao_6 = personagem_ficha["esquiva"] +  4 = personagem_ficha["esquiva"] and personagem_ficha["vida_atual"] + 1 = personagem_ficha["vida_atual"] and personagem_ficha["vida_max"] + 1 = personagem_ficha["vida_max"]
    
nivel_1 = random.choice(configuracao_nivel())
nivel_2 = random.choice(configuracao_nivel())
nivel_3 = random.choice(configuracao_nivel())
nivel_4 = random.choice(configuracao_nivel())
nivel_5 = random.choice(configuracao_nivel())
nivel_6 = random.choice(configuracao_nivel())
nivel_7 = random.choice(configuracao_nivel())
nivel_8 = random.choice(configuracao_nivel())
nivel_9 = random.choice(configuracao_nivel())
nivel_10 = random.choice(configuracao_nivel())
nivel_11 = random.choice(configuracao_nivel())
nivel_12 = random.choice(configuracao_nivel())
nivel_13 = random.choice(configuracao_nivel())
nivel_14 = random.choice(configuracao_nivel())
nivel_15 = random.choice(configuracao_nivel())

nivel_1
mostrar_personagem(personagem_ficha)
'''

from batalha import batalha_rei_caveira_gelido
from personagem import personagem_ficha
from guerreiro import guerreiro_ficha
from oponentes import rei_caveira_gélido

personagem_ficha = guerreiro_ficha.copy()
rei_ficha, _, _, _, _ = rei_caveira_gélido()
batalha_rei_caveira_gelido(personagem_ficha, rei_ficha)