from Playlist import Playlist

# Playlist de favoritos: só aceita músicas que já foram curtidas.
class PlaylistFavoritos(Playlist):
    def adicionar_musica(self, musica):
        if musica in self._musicas:
            print(f"'{musica.nome}' já está na playlist de favoritos.")
        elif not musica.curtida:
            print(f"'{musica.nome}' não é uma música favorita.")
        else:
            self._musicas.append(musica)
            print(f"'{musica.nome}' adicionada à playlist de favoritos.")