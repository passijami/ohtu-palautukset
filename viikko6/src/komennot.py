class Summa:
    def __init__(self, io):
        self.io = io
        self.edellinen_arvo = 0

    def suorita(self, arvo):
        self.edellinen_arvo = self.io.arvo()
        self.io.plus(arvo)

    def kumoa(self):
        self.io.nollaa()
        self.io.plus(self.edellinen_arvo)


class Erotus:
    def __init__(self, io):
        self.io = io
        self.edellinen_arvo = 0

    def suorita(self, arvo):
        self.edellinen_arvo = self.io.arvo()
        self.io.miinus(arvo)

    def kumoa(self):
        self.io.nollaa()
        self.io.plus(self.edellinen_arvo)


class Nollaus:
    def __init__(self, io):
        self.io = io
        self.edellinen_arvo = 0

    def suorita(self, arvo):
        self.edellinen_arvo = self.io.arvo()
        self.io.nollaa()

    def kumoa(self):
        self.io.nollaa()
        self.io.plus(self.edellinen_arvo)


class Tuntematon:
    def __init__(self, io):
        self.io = io

    def suorita(self, arvo):
        pass
