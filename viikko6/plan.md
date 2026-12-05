# Kyselykielen laajennus merkkijonopohjaiseksi

Tämä raportti kuvaa kokemuksia tehtävästä, jossa `query-language`-ohjelmaan lisättiin `parse(query)`-funktio merkkijonomuotoisten kyselyjen tukemiseksi.

## Miltä agentin ensimmäinen suunnitelma näytti ja mitä muutettiin?

Ensimmäinen suunnitelma oli melko yksityiskohtainen ja jakautui viiteen pieneen askeleeseen:

1. Testipohjan pystyttäminen (`src/tests/`, pytest-riippuvuus ja `pythonpath`-asetus).
2. Parserin API ja yksittäisen ehdon tuki (`team = ...`, `>=`, `<`) käyttäen `QueryBuilder`ia.
3. `and`-ketjun tuki.
4. `or`-tuki ja presedenssi (`and` sitoo vahvemmin) sekä ryhmien yhdistäminen `QueryBuilder().one_of(...)`-kutsulla.
5. Reunaehdot ja siistiminen (tyhjät syötteet, virheelliset muodot, ei-numeeriset arvot).

Suunnitelmaan tehtiin vain vähäisiä tarkennuksia toteutuksen aikana:

- Suunnitelmassa oli valinnainen kohta `index.py`:n päivittämisestä; se jätettiin pois, koska kyseessä oli vain esimerkki eikä pakollinen osa.
- Suunnitelmassa mainittiin "tuntematon kenttämuoto -> `ValueError`". Toteutuksessa attribuutin nimeä ei validoida parse-vaiheessa. Tuntematon attribuutti paljastuu vasta `getattr`-kutsussa match-vaiheessa.
- Testidata laajennettiin kattamaan myös PHI/EDM-pelaajia, jotta tehtävän 6 `or`-esimerkki voitiin testata deterministisesti ilman verkkohakua.


## Noudattiko agentti suunnitelmaa toteutusvaiheessa?

Kyllä, pääosin toteutus eteni suunnitelman mukaisessa järjestyksessä.

- Testipohja ja pytest-konfiguraatio luotiin ensin.
- `parse()` toteutettiin vaiheittain.
- Matcher-logiikkaa ei toteutettu uudelleen vaan kaikki rakennettiin `QueryBuilder`in kautta.
- Testit ajettiin jokaisen vaiheen jälkeen ja lopuksi koko testisarja hyväksyttiin (`5 passed`).


## Oliko agentin tuottama koodi ymmärrettävää ja rakenteeltaan selkeää?

Koodi pyrittiin pitämään pienenä ja selkeänä.

- `parse()` on julkinen ja yksinkertainen rajapinta.
- Apufunktiot `_parse_condition` ja `_build_group` erottavat ehtojen tulkinnan ja ryhmien rakentamisen toisistaan.
- Ratkaisu nojaa olemassa olevaan `QueryBuilder`-rajapintaan, joten vastuu matcher-olioiden luonnista pysyy yhdessä paikassa.
- Testit ovat luettavia ja käyttävät stub-lukijaa.

Parannettavaa voisi olla syötteen validoinnissa. Esim. tuntemattomien attribuuttien ja monimutkaisempien virheiden kohdalla voitaisiin antaa selkeämpiä virheilmoituksia.


## Opitko tehtävässä jotain uutta?

Tehtävässä tuli vastaan muutama hyödyllinen oivallus.

- Yksinkertainen kyselykieli on mahdollista toteuttaa ilman raskasta kirjastoa, kunhan operaattorien presedenssi hoidetaan jakamalla syöte ensin `or`-ryhmiin ja sitten `and`-ehtoihin.
- Builder-suunnittelumalli toimii hyvin myös silloin, kun matcherit rakennetaan merkkijonosta.
- Testien kirjoittaminen stub-datalla tekee merkkijonopohjaisen logiikan testaamisesta nopeaa ja toistettavaa.
- Mermaid-kaaviot ovat kätevä tapa havainnollistaa komponenttien välistä riippuvuutta Markdown-dokumentaatiossa.

Kaiken kaikkiaan tehtävä vahvisti käsitystä siitä, että pienet ja selkeät apufunktiot yhdessä olemassa olevan rakenteen kanssa tuottavat helposti ylläpidettävän kokonaisuuden.
