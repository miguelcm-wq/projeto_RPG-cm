import subprocess
import time
import msvcrt


def limpa_tela():
    subprocess.run(['cmd', '/c', 'cls'])


def mostrar_texto_devagar(texto, intervalo=0.05):
    print("Pressione P para pular o diálogo.")
    for indice, letra in enumerate(texto):
        print(letra, end="", flush=True)
        if msvcrt.kbhit() and msvcrt.getwch().lower() == "p":
            print(texto[indice + 1:], end="", flush=True)
            print()
            return True
        time.sleep(intervalo)
    print()
    return False