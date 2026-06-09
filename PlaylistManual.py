from Playlist import Playlist

# Playlist manual: aceita qualquer música selecionada pelo usuário.
class PlaylistManual(Playlist):
    def adicionar_musica(self, musica):
        if musica not in self._musicas:
            self._musicas.append(musica)
            print(f"'{musica.nome}' adicionada à playlist.")
        else:
            print(f"'{musica.nome}' já está na playlist.")
