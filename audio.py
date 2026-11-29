import ctypes


_musica_ativa = False
_som_ativo = False


def _executar_comando(comando):
    winmm = ctypes.windll.winmm
    resultado = winmm.mciSendStringW(comando, None, 0, None)
    if resultado:
        mensagem = ctypes.create_unicode_buffer(256)
        winmm.mciGetErrorStringW(resultado, mensagem, len(mensagem))
        raise RuntimeError(mensagem.value or f"Erro de áudio MCI: {resultado}")


def parar_musica():
    global _musica_ativa
    if _musica_ativa:
        _executar_comando("close musica")
        _musica_ativa = False


def tocar_musica(arquivo):
    global _musica_ativa
    parar_musica()
    _executar_comando(f'open "{arquivo}" type mpegvideo alias musica')
    _musica_ativa = True
    _executar_comando("play musica repeat")


def parar_som():
    global _som_ativo
    if _som_ativo:
        _executar_comando("close efeito")
        _som_ativo = False


def tocar_som(arquivo, esperar=False):
    global _som_ativo
    parar_som()
    _executar_comando(f'open "{arquivo}" type mpegvideo alias efeito')
    _som_ativo = True

    if esperar:
        try:
            _executar_comando("play efeito wait")
        finally:
            parar_som()
    else:
        _executar_comando("play efeito")
