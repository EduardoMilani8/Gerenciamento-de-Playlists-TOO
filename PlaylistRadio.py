from Playlist import Playlist

# Playlist de rádio: gerada no momento da criação com músicas do mesmo gênero base.
class PlaylistRadio(Playlist):
    def __init__(self, nome, genero_base, musicas=None):
        super().__init__(nome)
        self._genero_base = genero_base
        if musicas is None:
            musicas = []
        for musica in musicas:
            self.adicionar_musica(musica, silencioso=True)

    @property
    def genero_base(self):
        return self._genero_base

    def adicionar_musica(self, musica, silencioso=False):
        if musica in self._musicas:
            if not silencioso:
                print(f"'{musica.nome}' já está na playlist de rádio.")
        elif musica.genero != self._genero_base:
            if not silencioso:
                print(f"'{musica.nome}' não foi adicionada porque não é {self._genero_base}.")
        else:
            self._musicas.append(musica)
            if not silencioso:
                print(f"'{musica.nome}' adicionada à playlist de rádio {self._genero_base}.")
