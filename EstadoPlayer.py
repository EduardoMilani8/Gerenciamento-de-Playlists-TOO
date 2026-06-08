class EstadoPlayer:
    def play(self, player):
        raise NotImplementedError

    def pause(self, player):
        raise NotImplementedError

    def stop(self, player):
        raise NotImplementedError


class EstadoTocando(EstadoPlayer):
    def play(self, player):
        print("Já está tocando.")

    def pause(self, player):
        player.estado = EstadoPausado()
        print("Mudou para Pausado.")

    def stop(self, player):
        player.estado = EstadoParado()
        print("Mudou para Parado.")


class EstadoPausado(EstadoPlayer):
    def play(self, player):
        player.estado = EstadoTocando()
        print("Mudou para Tocando.")

    def pause(self, player):
        print("Já está pausado.")

    def stop(self, player):
        player.estado = EstadoParado()
        print("Mudou para Parado.")


class EstadoParado(EstadoPlayer):
    def play(self, player):
        player.estado = EstadoTocando()
        print("Mudou para Tocando.")

    def pause(self, player):
        print("Não está tocando.")

    def stop(self, player):
        print("Já está parado.")


