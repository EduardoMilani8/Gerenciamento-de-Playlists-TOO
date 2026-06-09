from Musica import Musica
from PlaylistFactory import PlaylistFactory
from Player import Player


def main():
    musicas = [
        Musica("Stairway to Heaven", "Led Zeppelin", "rock", 482),
        Musica("Billie Jean", "Michael Jackson", "pop", 294),
        Musica("Sweet Child O' Mine", "Guns N' Roses", "rock", 356),
        Musica("Like a Prayer", "Madonna", "pop", 342),
        Musica("Take On Me", "a-ha", "synthpop", 225),
        Musica("Livin' on a Prayer", "Bon Jovi", "rock", 250),
        Musica("With or Without You", "U2", "rock", 296),
        Musica("Every Breath You Take", "The Police", "rock", 258),
        Musica("Africa", "Toto", "rock", 295),
        Musica("Beat It", "Michael Jackson", "pop", 258),
        Musica("Another One Bites the Dust", "Queen", "rock", 215),
        Musica("Purple Rain", "Prince", "pop", 512),
        Musica("Eye of the Tiger", "Survivor", "rock", 245),
        Musica("Careless Whisper", "George Michael", "pop", 300),
        Musica("Don't Stop Believin'", "Journey", "rock", 251),
        Musica("Girls Just Want to Have Fun", "Cyndi Lauper", "pop", 238),
        Musica("Summer of '69", "Bryan Adams", "rock", 215),
        Musica("Thriller", "Michael Jackson", "pop", 358),
        Musica("Nothing Else Matters", "Metallica", "metal", 388),
        Musica("Smells Like Teen Spirit", "Nirvana", "grunge", 301),
        Musica("Wonderwall", "Oasis", "britpop", 258),
        Musica("Losing My Religion", "R.E.M.", "alternative", 269),
        Musica("Zombie", "The Cranberries", "alternative", 306),
        Musica("Creep", "Radiohead", "alternative", 238),
        Musica("Enter Sandman", "Metallica", "metal", 331),
        Musica("November Rain", "Guns N' Roses", "rock", 537),
        Musica("Under the Bridge", "Red Hot Chili Peppers", "rock", 264),
        Musica("Black Hole Sun", "Soundgarden", "grunge", 318),
        Musica("Linger", "The Cranberries", "alternative", 274),
        Musica("Californication", "Red Hot Chili Peppers", "rock", 329),
        Musica("No Scrubs", "TLC", "r&b", 214),
        Musica("Wannabe", "Spice Girls", "pop", 173),
        Musica("Baby One More Time", "Britney Spears", "pop", 211),
        Musica("I Want It That Way", "Backstreet Boys", "pop", 213),
        Musica("Waterfalls", "TLC", "r&b", 279),
        Musica("Gangsta's Paradise", "Coolio", "rap", 240),
        Musica("Juicy", "The Notorious B.I.G.", "rap", 300),
        Musica("California Love", "2Pac", "rap", 284),
        Musica("Ice Ice Baby", "Vanilla Ice", "rap", 271),
        Musica("Around the World", "Daft Punk", "electronic", 431),
        Musica("Blue (Da Ba Dee)", "Eiffel 65", "dance", 283),
        Musica("Sandstorm", "Darude", "electronic", 224),
        Musica("Believe", "Cher", "dance", 239),
        Musica("Killing in the Name", "Rage Against the Machine", "metal", 314),
        Musica("Paranoid Android", "Radiohead", "alternative", 387),
        Musica("Basket Case", "Green Day", "punk", 181),
        Musica("Good Riddance (Time of Your Life)", "Green Day", "punk", 153),
        Musica("The Final Countdown", "Europe", "rock", 312),
        Musica("Everybody Wants to Rule the World", "Tears for Fears", "new wave", 251),
        Musica("Tainted Love", "Soft Cell", "synthpop", 160),
        Musica("Take My Breath Away", "Berlin", "pop", 252),
        Musica("Enjoy the Silence", "Depeche Mode", "synthpop", 255),
        Musica("Blue Monday", "New Order", "new wave", 447),
    ]

    factory = PlaylistFactory()
    player = Player()
    playlists = []

    while True:
        print("\n=== PLAYLISTS ===")
        print("1. Criar playlist")
        print("2. Adicionar música à playlist")
        print("3. Remover música da playlist")
        print("4. Listar músicas da playlist")
        print("5. Curtir/descurtir música")
        print("6. Carregar playlist no player")
        print("\n=== PLAYER ===")
        print("7. Play")
        print("8. Pause")
        print("9. Stop")
        print("10. Próxima música")
        print("11. Música anterior")
        print("12. Mostrar estado atual")
        print("\n0. Sair")

        opcao = input("\nEscolha: ").strip()

        if opcao == "0":
            print("Encerrando...")
            break
        elif opcao == "1":
            tipo = input("Tipo de playlist (manual/favoritos/radio): ").strip().lower()
            nome = input("Nome da playlist: ").strip()

            if tipo == "radio":
                genero_base = input("Gênero base da playlist de rádio: ").strip().lower()
                musicas_radio = [m for m in musicas if m.genero.lower() == genero_base]
                try:
                    playlist = factory.criar(tipo, nome, genero_base, musicas_radio)
                except ValueError as err:
                    print(err)
                    continue
            else:
                try:
                    playlist = factory.criar(tipo, nome)
                except ValueError as err:
                    print(err)
                    continue

            playlists.append(playlist)
            print(f"Playlist '{playlist.nome}' criada.")
        elif opcao == "2":
            if not playlists:
                print("Não há playlists disponíveis.")
                continue

            print("Playlists disponíveis:")
            for i, playlist in enumerate(playlists, 1):
                print(f"{i}. {playlist.nome} ({playlist.__class__.__name__})")

            escolha = input("Escolha a playlist: ").strip()
            if not escolha.isdigit():
                print("Seleção inválida.")
                continue

            indice = int(escolha) - 1
            if indice < 0 or indice >= len(playlists):
                print("Número de playlist inválido.")
                continue

            playlist = playlists[indice]
            print("Músicas disponíveis:")
            for i, musica in enumerate(musicas, 1):
                print(f"{i}. {musica.nome} — {musica.artista} ({musica.genero})")

            escolha = input("Escolha a música: ").strip()
            if not escolha.isdigit():
                print("Seleção inválida.")
                continue

            indice_musica = int(escolha) - 1
            if indice_musica < 0 or indice_musica >= len(musicas):
                print("Número de música inválido.")
                continue

            playlist.adicionar_musica(musicas[indice_musica])
        elif opcao == "3":
            if not playlists:
                print("Não há playlists disponíveis.")
                continue

            print("Playlists disponíveis:")
            for i, playlist in enumerate(playlists, 1):
                print(f"{i}. {playlist.nome} ({playlist.__class__.__name__})")

            escolha = input("Escolha a playlist: ").strip()
            if not escolha.isdigit():
                print("Seleção inválida.")
                continue

            indice = int(escolha) - 1
            if indice < 0 or indice >= len(playlists):
                print("Número de playlist inválido.")
                continue

            playlist = playlists[indice]
            if not playlist.musicas:
                print("Playlist vazia.")
                continue

            print("Músicas na playlist:")
            for i, musica in enumerate(playlist.musicas, 1):
                print(f"{i}. {musica.nome} — {musica.artista}")

            escolha = input("Escolha a música para remover: ").strip()
            if not escolha.isdigit():
                print("Seleção inválida.")
                continue

            indice_musica = int(escolha) - 1
            if indice_musica < 0 or indice_musica >= len(playlist.musicas):
                print("Número de música inválido.")
                continue

            playlist.remover_musica(playlist.musicas[indice_musica])
        elif opcao == "4":
            if not playlists:
                print("Não há playlists disponíveis.")
                continue

            print("Playlists disponíveis:")
            for i, playlist in enumerate(playlists, 1):
                print(f"{i}. {playlist.nome} ({playlist.__class__.__name__})")

            escolha = input("Escolha a playlist: ").strip()
            if not escolha.isdigit():
                print("Seleção inválida.")
                continue

            indice = int(escolha) - 1
            if indice < 0 or indice >= len(playlists):
                print("Número de playlist inválido.")
                continue

            playlists[indice].listar_musicas()
        elif opcao == "5":
            print("Músicas do sistema:")
            for i, musica in enumerate(musicas, 1):
                coracao = "♥" if musica.curtida else "♡"
                print(f"{i}. {musica.nome} — {musica.artista} {coracao}")

            escolha = input("Escolha a música: ").strip()
            if not escolha.isdigit():
                print("Seleção inválida.")
                continue

            indice_musica = int(escolha) - 1
            if indice_musica < 0 or indice_musica >= len(musicas):
                print("Número de música inválido.")
                continue

            musica = musicas[indice_musica]
            if musica.curtida:
                musica.descurtir()
                print(f"'{musica.nome}' descurtida.")
            else:
                musica.curtir()
                print(f"'{musica.nome}' curtida.")
        elif opcao == "6":
            if not playlists:
                print("Não há playlists disponíveis para carregar.")
                continue

            print("Playlists disponíveis:")
            for i, playlist in enumerate(playlists, 1):
                print(f"{i}. {playlist.nome} ({playlist.__class__.__name__})")

            escolha = input("Escolha o número da playlist para carregar: ").strip()
            if not escolha.isdigit():
                print("Seleção inválida.")
                continue

            indice = int(escolha) - 1
            if indice < 0 or indice >= len(playlists):
                print("Número de playlist inválido.")
                continue

            player.carregar(playlists[indice])
        elif opcao == "7":
            player.play()
        elif opcao == "8":
            player.pause()
        elif opcao == "9":
            player.stop()
        elif opcao == "10":
            player.proxima()
        elif opcao == "11":
            player.anterior()
        elif opcao == "12":
            estado = player.estado.__class__.__name__
            print(f"Estado do player: {estado}")
            if hasattr(player, "_playlist_atual") and player._playlist_atual is not None:
                print(f"Playlist carregada: {player._playlist_atual.nome}")
                if player._indice_atual is not None and player._playlist_atual.musicas:
                    musica = player._playlist_atual.musicas[player._indice_atual]
                    print(f"Música atual: {musica.nome} — {musica.artista}")
            else:
                print("Nenhuma playlist carregada.")
        else:
            print("Opção ainda não implementada.")


main()
