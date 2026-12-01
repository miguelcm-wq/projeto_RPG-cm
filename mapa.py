import tkinter as tk
import threading

from PIL import Image, ImageTk
from audio import tocar_musica


MAPA_CIDADE = "Felltharia.jpg"
MAPA_FLORESTA = "Floresta Sombria.jpg"
MAPA_FROSTHELL = "FrostHell.jpg"
IMAGEM_CASTELO_CONGELADO = "Castelo Congelado.jpg"


def mostrar_mapa(arquivo, titulo, musica=None):
    janela = tk.Tk()
    janela.title(titulo)

    imagem = Image.open(arquivo)
    imagem = imagem.resize((854, 480))
    foto = ImageTk.PhotoImage(imagem)

    label = tk.Label(janela, image=foto)
    label.pack()
    janela.lift()
    if musica:
        janela.update()
        tocar_musica(musica)
    janela.mainloop()


def mostrar_mapa_em_segundo_plano(arquivo, titulo):
    thread = threading.Thread(
        target=mostrar_mapa,
        args=(arquivo, titulo),
        daemon=True
    )
    thread.start()


if __name__ == "__main__":
    from mapa_felltharia import explorar_felltharia

    nome = input("Qual é o nome do personagem? ")
    classe = input("Qual é a classe do personagem? ")
    explorar_felltharia(nome, classe)