class Summa:
    def __init__(self, io):
        self.io = io

    def suorita(self, arvo):
        self.io.plus(arvo)


class Erotus:
    def __init__(self, io):
        self.io = io

    def suorita(self, arvo):
        self.io.miinus(arvo)


class Nollaus:
    def __init__(self, io):
        self.io = io

    def suorita(self, arvo):
        self.io.nollaa()


class Kumoa:
    def __init__(self, io):
        self.io = io

    def suorita(self, arvo):
        self.io.kumoa()


class Tuntematon:
    def __init__(self, io):
        self.io = io

    def suorita(self, arvo):
        pass

