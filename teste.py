from batalha import batalha_goblin_nv1
from guerreiro import guerreiro_ficha

guerreiro_ficha["nome"] = "Guerreiro"
guerreiro_ficha["base_vida_max"] = guerreiro_ficha["vida_max"]
guerreiro_ficha["bonus_vida"] = 0
guerreiro_ficha["bonus_esquiva"] = 0
guerreiro_ficha["bonus_defesa"] = 0
guerreiro_ficha["bonus_congelamento"] = 0

batalha_goblin_nv1(guerreiro_ficha)