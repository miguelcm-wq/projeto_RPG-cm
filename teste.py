
from batalha import batalha_goblin_nv1
from personagem import personagem_ficha, mostrar_personagem
from guerreiro import guerreiro_ficha
from oponentes import goblin_ficha as criar_goblin_ficha, rei_caveira_gélido

personagem_ficha = guerreiro_ficha

batalha_goblin_nv1(personagem_ficha)
mostrar_personagem(personagem_ficha)




'''from batalha import batalha_rei_caveira_gelido
from personagem import personagem_ficha
from guerreiro import guerreiro_ficha
from oponentes import rei_caveira_gélido

personagem_ficha = guerreiro_ficha.copy()
rei_ficha, _, _, _, _ = rei_caveira_gélido()
batalha_rei_caveira_gelido(personagem_ficha, rei_ficha)'''