arqueiro_ficha = {
"vida_max": 60, 
"vida_atual": 60, 
"ataque": 3, 
"defesa": 2, 
"esquiva": 14,
"dano_min": 10,
"dano_max": 15,
"pocao_cura": 0,
"moedas": 0,
"xp": 0,
"nivel": 1
}

def mostrar_arqueiro(arqueiro_ficha):
    print('=' * 30)
    print('Arqueiro'.center(30))
    print(f'vida: {arqueiro_ficha["vida_atual"]} / {arqueiro_ficha["vida_max"]}')
    print(f'ataque: {arqueiro_ficha["ataque"]}')
    print(f'defesa: {arqueiro_ficha["defesa"]}')
    print(f'esquiva: {arqueiro_ficha["esquiva"]}')
    print('=' * 30)