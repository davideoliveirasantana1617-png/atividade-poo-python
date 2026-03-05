class Posto():
    def __init__(self,nome):
        self.nome = nome
        self.frentistas = 11

    def contratar(self):
        print("Contratar um frentista")
        print(self.nome)

    def demitir(self):
        print("Demitindo um frentista")
        print(self.nome)

    def encher_tanque(self):
        print("encher o tanque")
        print(self.nome)

Posto1 = Posto("ipiranga")
Posto2 = Posto("shell")
Posto3 = Posto("petrobras")

print(Posto1.contratar())
print(Posto2.demitir())
print(Posto3.encher_tanque())