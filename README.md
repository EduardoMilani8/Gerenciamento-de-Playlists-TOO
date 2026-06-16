# Gerenciador de Playlists Musicais

Trabalho final da disciplina de Tecnologia Orientada a Objetos (TOO) do curso de
Bacharelado em Ciência da Computação (BCC) no IFSUL Campus Passo Fundo.

O projeto simula um gerenciador de playlists musicais no terminal: o usuário cria
playlists de tipos diferentes (manual, favoritos e rádio), adiciona músicas e
controla a reprodução por meio de um player com estados.

O objetivo é exercitar os quatro pilares da Programação Orientada a Objetos e dois
padrões de projeto: **Factory** e **State** (vistos em aula) e **Singleton**
(padrão adicional pesquisado).

---

## Funcionalidades

- Criação de playlists a partir de um identificador textual, sem que o restante do
  sistema conheça as classes concretas (Factory).
- Três tipos de playlist com comportamentos distintos: Manual (livre), Favoritos
  (só músicas curtidas, sem duplicata) e Rádio (autopreenchida por gênero).
- Player com estados bem definidos: Tocando, Pausado e Parado — cada estado reage
  diferente ao mesmo comando (State).
- Instância única do player garantida em todo o sistema (Singleton).
- Navegação entre músicas: próxima e anterior.
- Curtir e descurtir músicas do sistema.
- Menu interativo no terminal para todas as operações.

---

## Como executar

Requer apenas Python 3.10+ (nenhuma dependência externa).

```bash
python main.py
```

O menu permite criar playlists, adicionar e remover músicas, curtir faixas e
controlar o player com play, pause, stop e navegação.

---

## Estrutura do projeto

```
.
├── main.py                  # menu interativo (ponto de entrada)
├── Musica.py                # classe de dados com encapsulamento
├── Playlist.py              # classe base abstrata das playlists
├── PlaylistManual.py        # playlist livre, sem restrição
├── PlaylistFavoritos.py     # playlist só com músicas curtidas
├── PlaylistRadio.py         # playlist autopreenchida por gênero
├── PlaylistFactory.py       # fábrica de playlists (padrão Factory)
├── EstadoPlayer.py          # estados do player + classes concretas (padrão State)
└── Player.py                # player com Singleton e delegação de estado
```

---

## Diagrama de classes

O diagrama abaixo é renderizado automaticamente pelo GitHub. Convenções: `+`
público, `-` privado (prefixo `_` no código); `<<abstract>>` marca classes
abstratas; `<|--` herança, `..>` dependência/associação.

```mermaid
classDiagram
    direction TB

    %% ===== Musica =====
    class Musica {
        -str _nome
        -str _artista
        -str _genero
        -int _duracao
        -bool _curtida
        +curtir() void
        +descurtir() void
        +nome() str
        +artista() str
        +genero() str
        +duracao() int
        +curtida() bool
    }

    %% ===== Playlist =====
    class Playlist {
        <<abstract>>
        -str _nome
        -list _musicas
        +adicionar_musica(musica)* void
        +remover_musica(musica) void
        +listar_musicas() void
        +nome() str
        +musicas() list
    }

    class PlaylistManual {
        +adicionar_musica(musica) void
    }

    class PlaylistFavoritos {
        +adicionar_musica(musica) void
    }

    class PlaylistRadio {
        -str _genero_base
        +adicionar_musica(musica, silencioso) void
        +genero_base() str
    }

    %% ===== Factory =====
    class PlaylistFactory {
        +criar(tipo, nome, genero_base, musicas) Playlist
    }

    %% ===== Estado =====
    class EstadoPlayer {
        <<abstract>>
        +play(player)* void
        +pause(player)* void
        +stop(player)* void
    }

    class EstadoTocando {
        +play(player) void
        +pause(player) void
        +stop(player) void
    }

    class EstadoPausado {
        +play(player) void
        +pause(player) void
        +stop(player) void
    }

    class EstadoParado {
        +play(player) void
        +pause(player) void
        +stop(player) void
    }

    %% ===== Player =====
    class Player {
        -Player _instancia
        -EstadoPlayer _estado
        -Playlist _playlist_atual
        -int _indice_atual
        +get_instancia()$ Player
        +carregar(playlist) void
        +play() void
        +pause() void
        +stop() void
        +proxima() void
        +anterior() void
    }

    %% ===== Heranças =====
    Playlist <|-- PlaylistManual
    Playlist <|-- PlaylistFavoritos
    Playlist <|-- PlaylistRadio
    EstadoPlayer <|-- EstadoTocando
    EstadoPlayer <|-- EstadoPausado
    EstadoPlayer <|-- EstadoParado

    %% ===== Associações =====
    PlaylistFactory ..> Playlist : cria
    Player ..> EstadoPlayer : delega
    Player ..> Playlist : carrega
    Playlist o-- Musica : contém
```

---

## Descrição das classes

| Classe | Arquivo | Responsabilidade |
|---|---|---|
| `Musica` | Musica.py | Objeto de dados com atributos privados e acesso via properties. Permite curtir e descurtir. |
| `Playlist` | Playlist.py | Base abstrata de todas as playlists. Define o contrato `adicionar_musica` e implementa `remover_musica` e `listar_musicas`. |
| `PlaylistManual` | PlaylistManual.py | Adiciona qualquer música sem restrição, apenas verifica duplicata. |
| `PlaylistFavoritos` | PlaylistFavoritos.py | Só aceita músicas curtidas e rejeita duplicatas. |
| `PlaylistRadio` | PlaylistRadio.py | Autopreenchida por gênero na criação. Adições manuais também filtradas por gênero. |
| `PlaylistFactory` | PlaylistFactory.py | Cria a playlist concreta a partir de um nome textual (Factory). Tipos desconhecidos resultam em `ValueError`. |
| `EstadoPlayer` | EstadoPlayer.py | Interface abstrata dos estados do player. |
| `EstadoTocando` | EstadoPlayer.py | Comportamento do player enquanto toca. |
| `EstadoPausado` | EstadoPlayer.py | Comportamento do player enquanto pausado. |
| `EstadoParado` | EstadoPlayer.py | Comportamento do player enquanto parado. |
| `Player` | Player.py | Instância única (Singleton) que controla a reprodução delegando ao estado atual (State). |

---

## Pilares da POO aplicados

- **Abstração** — `Playlist` é uma classe abstrata (`ABC`) com `adicionar_musica`
  marcado como `@abstractmethod`. `EstadoPlayer` define o contrato `play`, `pause`
  e `stop` sem implementação. Nenhuma das duas pode ser instanciada diretamente.

- **Encapsulamento** — todos os atributos de `Musica` e `Player` são privados
  (prefixo `_`) e acessados via `@property`. O estado interno do player só muda
  através dos métodos `play`, `pause` e `stop`.

- **Herança** — `PlaylistManual`, `PlaylistFavoritos` e `PlaylistRadio` herdam de
  `Playlist` e reaproveitam `remover_musica` e `listar_musicas`. Os três estados
  herdam de `EstadoPlayer`.

- **Polimorfismo** — `adicionar_musica` tem a mesma assinatura nas três playlists
  mas comportamentos completamente distintos. O player chama `play`, `pause` e
  `stop` no estado atual sem saber qual estado é — cada um responde à sua maneira.

---

## Padrões de projeto

### Factory — `PlaylistFactory`

A fábrica centraliza a criação das playlists. O método `criar(tipo, nome, ...)`
recebe um identificador textual e instancia a classe correta. Com isso, o `main.py`
cria playlists sem importar nem conhecer as classes concretas — depende apenas da
abstração `Playlist`. A `PlaylistRadio` recebe também o gênero base e a lista de
músicas do sistema, autopreenchendo-se na criação.

### State — `EstadoPlayer` e estados concretos

O `Player` mantém um atributo `_estado` apontando para o estado atual e delega
todos os comandos a ele. Cada estado implementa `play`, `pause` e `stop` de forma
diferente: `EstadoTocando.play()` avisa que já está tocando; `EstadoPausado.play()`
retoma a reprodução mudando o estado para `EstadoTocando`. Sem o padrão, o player
teria blocos `if/else` em cada método verificando o estado atual — com State, cada
classe sabe exatamente o que fazer.

### Singleton — `Player`

O `Player` sobrescreve `__new__` para garantir que apenas uma instância exista em
todo o sistema. O `__init__` usa `hasattr` para inicializar o estado apenas na
primeira criação, evitando que chamadas subsequentes a `Player()` resetem o estado
atual. Isso reflete o comportamento real de um player de música — existe apenas um
tocando por vez.

---

## Detalhamento de Aprendizado

**Principal aprendizado:** padrões de projeto resolvem problemas diferentes e podem
conviver no mesmo objeto — o Singleton garante instância única, o State organiza o
comportamento por estado, e a Factory centraliza a criação. A separação de
responsabilidades torna o sistema mais fácil de entender, estender e apresentar.

---

## Declaração de Uso de IA

- [x] Utilizei IA como ferramenta de apoio.

**Ferramenta(s):** Claude (Anthropic).

**Finalidade:** auxílio no aprendizado dos conceitos de POO e padrões de projeto
por meio de perguntas guiadas, revisão de código implementado pelo aluno e
esclarecimento de dúvidas pontuais (diferença entre `_` e `__`, funcionamento do
`__new__` no Singleton, integração entre State e Singleton).

**Validação:** declaro que todo o código foi escrito, lido, testado e ajustado por
mim. A IA foi utilizada como ferramenta de estudo — semelhante a um professor
tirando dúvidas — e não como geradora de código. A responsabilidade pela
arquitetura, pelas decisões de design e pela correção do código é inteiramente
minha.
