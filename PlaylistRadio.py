from Playlist import Playlist

class PlaylistRadio(Playlist):
    def __init__(self, nome, genero_base):
        super().__init__(nome)
        self._genero_base = genero_base

    @property
    def genero_base(self):
        return self._genero_base

    def adicionar_musica(self, musica):
        if musica in self._musicas:
            print(f"'{musica.nome}' já está na playlist de rádio.")
        elif musica.genero != self._genero_base:
            print(f"'{musica.nome}' não foi adicionada porque não é {self._genero_base}.")
        else:
            self._musicas.append(musica)
            print(f"'{musica.nome}' adicionada à playlist de rádio {self._genero_base}.")