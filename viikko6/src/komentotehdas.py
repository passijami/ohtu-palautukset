from komento import Komento
from komennot import Summa, Erotus, Nollaus, Kumoa, Tuntematon


class Komentotehdas:
    def __init__(self, io):
        self.io = io
        self.komennot = {
            Komento.SUMMA: Summa(io),
            Komento.EROTUS: Erotus(io),
            Komento.NOLLAUS: Nollaus(io),
            Komento.KUMOA: Kumoa(io)
        }

    def hae(self, komento):
        if komento in self.komennot:
            return self.komennot[komento]

        return Tuntematon(self.io)
