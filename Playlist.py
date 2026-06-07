from abc import ABC, abstractmethod

class Playlist(ABC):
    def __init__(self, nome):
        self._nome = nome
        self._musicas = []

    @property
    def nome(self):
        return self._nome
    
    @property
    def musicas(self):
        return self._musicas
    
    @abstractmethod
    def adicionar_musica(self, musica):
        pass

    def remover_musica(self, musica):
        if musica in self._musicas:
            self._musicas.remove(musica)
            print(f"'{musica.nome}' removida da playlist.")
        else:
            print(f"'{musica.nome}' não encontrada na playlist.")  

    def listar_musicas(self):
        if not self._musicas:
            print("Playlist vazia.")
        else:
            for i, musica in enumerate(self._musicas, 1):
                print(f"{i}. {musica.nome} — {musica.artista}")
