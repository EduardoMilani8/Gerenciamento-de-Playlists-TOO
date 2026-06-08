from EstadoPlayer import EstadoParado
from EstadoPlayer import EstadoTocando

class Player:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    def __init__(self):
        if not hasattr(self, "estado"):
            self.estado = EstadoParado()
            self._playlist_atual = None
            self._indice_atual = None

    def carregar(self, playlist):
        self._playlist_atual = playlist
        self._indice_atual = 0 if playlist.musicas else None
        print(f"Playlist '{playlist.nome}' carregada.")

    def play(self):
        if self._playlist_atual is None:
            print("Nenhuma playlist carregada.")
            return

        if not self._playlist_atual.musicas:
            print("Playlist vazia.")
            return

        if self._indice_atual is None or self._indice_atual < 0 or self._indice_atual >= len(self._playlist_atual.musicas):
            self._indice_atual = 0

        self.estado.play(self)
        if isinstance(self.estado, EstadoTocando):
            musica = self._playlist_atual.musicas[self._indice_atual]
            print(f"Tocando: {musica.nome} — {musica.artista}")

    def pause(self):
        self.estado.pause(self)

    def stop(self):
        self.estado.stop(self)

    def proxima(self):
        if self._playlist_atual is None or not self._playlist_atual.musicas:
            print("Nenhuma música carregada.")
            return

        if self._indice_atual is None:
            self._indice_atual = 0
            print("Primeira música selecionada.")
        elif self._indice_atual < len(self._playlist_atual.musicas) - 1:
            self._indice_atual += 1
            print("Próxima música selecionada.")
        else:
            print("Já está na última música.")
            return

        if isinstance(self.estado, EstadoTocando):
            self.play()

    def anterior(self):
        if self._playlist_atual is None or not self._playlist_atual.musicas:
            print("Nenhuma música carregada.")
            return

        if self._indice_atual is None:
            self._indice_atual = 0
            print("Primeira música selecionada.")
        elif self._indice_atual > 0:
            self._indice_atual -= 1
            print("Música anterior selecionada.")
        else:
            print("Já está na primeira música.")
            return

        if isinstance(self.estado, EstadoTocando):
            self.play()

    def __str__(self):
        return f"Player({self.estado.__class__.__name__})"
