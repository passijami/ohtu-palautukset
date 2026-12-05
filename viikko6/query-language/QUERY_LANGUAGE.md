# Kyselykieli (Query Language)

Tämä moduuli mahdollistaa pelaajahakujen määrittämisen merkkijonona. Merkkijono parsitaan matcher-olioksi, jota voi käyttää suoraan `Statistics.matches(matcher)`-metodin kanssa.

## Syntaksi

### Tuetut ehdot

| Muoto | Merkitys | Esimerkki |
|---|---|---|
| `team = <joukkue>` | Pelaaja edustaa joukkuetta | `team = NYR` |
| `<attribuutti> >= <luku>` | Attribuutin arvo on vähintään annettu | `goals >= 10` |
| `<attribuutti> < <luku>` | Attribuutin arvo on pienempi kuin annettu | `goals < 20` |

Attribuuttina voidaan käyttää `Player`-olion kenttiä/ominaisuuksia, kuten `goals`, `assists` tai `points`.

### Loogiset operaattorit

- `and`: kaikki ehdot toteutuvat
- `or`: vähintään yksi ehtoryhmä toteutuu
- `and` sitoo vahvemmin kuin `or`

Esimerkki:

```python
from query_parser import parse
from statistics import Statistics
from player_reader import PlayerReader

url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(url))

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

Tuloste:

```text
Alexis Lafrenière    NYR          17 + 28 = 45
Jonny Brodzinski     NYR          12 + 7  = 19
Adam Fox             NYR          10 + 51 = 61
```

`or`-esimerkki (tehtävän 6 mukainen):

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50"
)
```

Kysely tulkitaan ryhminä:

```text
(team = PHI and assists >= 10 and goals < 10) or (team = EDM and points >= 50)
```

Virheellinen tai tyhjä kysely nostaa `ValueError`-poikkeuksen.

## Toteutus

Toteutus on tiedostossa `src/query_parser.py` ja se käyttää olemassa olevaa `QueryBuilder`-luokkaa. Parseri ei toteuta matcher-logiikkaa uudelleen.

### Rakenteet

- `parse(query)`: julkinen API, palauttaa matcher-olion.
- `_parse_condition(token)`: validoi ja tulkitsee yhden ehdon (`team = ...`, `>=`, `<`).
- `_build_group(group)`: rakentaa yhden `and`-ryhmän `QueryBuilder`-ketjulla.
- `QueryBuilder`: luo varsinaiset matcherit (`PlaysIn`, `HasAtLeast`, `HasFewerThan`, `And`, `Or`).

### Parsinnan kulku

```mermaid
flowchart TD
    A["parse(query)"] --> B["Jaa ' or ' -operaattorilla"]
    B --> C["Ryhmä 1: and-ehdot"]
    B --> D["Ryhmä N: and-ehdot"]
    C --> E["Jaa ' and ' -operaattorilla"]
    E --> F["_parse_condition()"]
    F --> G["QueryBuilder\nplays_in / has_at_least / has_fewer_than"]
    G --> H["Ryhmän matcher (build)"]
    D --> I["..."]
    H --> J{"Ryhmiä > 1?"}
    I --> J
    J -- Ei --> K["Palauta ryhmän matcher"]
    J -- Kyllä --> L["QueryBuilder().one_of(*ryhmät).build()"]
    L --> M["Palauta yhdistetty matcher"]
```

### Komponentit

```mermaid
flowchart LR
    U["Käyttäjä / index.py"] --> P["query_parser.parse()"]
    P --> QB["QueryBuilder"]
    QB --> MA["matchers.py\nAnd / Or / PlaysIn / HasAtLeast / HasFewerThan / All"]
    P --> S["Statistics.matches(matcher)"]
    MA --> S
    S --> R["Suodatetut Player-oliot"]
```

### Esimerkki ehtojen muuntumisesta

Kysely:

```text
team = NYR and goals >= 10 and goals < 20
```

Rakentuu samaan lopputulokseen kuin käsin kirjoitettu builder-kutsu:

```python
QueryBuilder()
    .plays_in("NYR")
    .has_at_least(10, "goals")
    .has_fewer_than(20, "goals")
    .build()
```

`or`-tapauksessa jokainen ryhmä rakennetaan erikseen, ja ryhmät yhdistetään:

```python
QueryBuilder().one_of(group1_matcher, group2_matcher).build()
```

Tämä täyttää reunaehdon: parsinta hyödyntää `QueryBuilder`-luokkaa eikä kopioi matcher-luokkien vertailulogiikkaa.
