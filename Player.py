from EstadoPlayer import EstadoParado


class Player:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    def __init__(self):
        if not hasattr(self, "estado"):
            self.estado = EstadoParado()

    def play(self):
        self.estado.play(self)

    def pause(self):
        self.estado.pause(self)

    def stop(self):
        self.estado.stop(self)

    def __str__(self):
        return f"Player({self.estado.__class__.__name__})"
