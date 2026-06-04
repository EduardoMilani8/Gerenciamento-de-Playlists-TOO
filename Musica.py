class Musica:
    def __init__(self, nome, artista, genero, duracao):
        self._nome = nome
        self._artista = artista
        self._genero = genero
        self._duracao = duracao
        self._curtida = False

    @property
    def nome(self):
        return self._nome

    @property
    def artista(self):
        return self._artista

    @property
    def genero(self):
        return self._genero

    @property
    def duracao(self):
        return self._duracao

    @property
    def curtida(self):
        return self._curtida
    
    def curtir(self):
        self._curtida = True

    def descurtir(self):
        self._curtida = False