from Playlist import Playlist
from PlaylistManual import PlaylistManual
from PlaylistFavoritos import PlaylistFavoritos
from PlaylistRadio import PlaylistRadio

class PlaylistFactory:
    def criar(self, tipo, nome, genero_base=None, musicas=None):
        tipo_normalizado = tipo.strip().lower()

        if tipo_normalizado == "manual":
            return PlaylistManual(nome)
        elif tipo_normalizado == "favoritos":
            return PlaylistFavoritos(nome)
        elif tipo_normalizado == "radio":
            if genero_base is None:
                raise ValueError("PlaylistRadio requer um genero_base.")
            return PlaylistRadio(nome, genero_base, musicas)
        else:
            raise ValueError(f"Tipo de playlist desconhecido: {tipo}")
