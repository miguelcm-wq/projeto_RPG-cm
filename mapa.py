import tkinter as tk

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