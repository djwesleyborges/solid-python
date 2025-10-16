class Estoquista:
    def baixar_estoque(self):
        pass


class Faturista:
    def faturar(self):
        pass

    def calcular_icms(self):
        pass

    def calcular_pis(self):
        pass

    def calcular_cofins(self):
        pass


class Vendedora:  # VendasService

    def __init__(self, estoquista: Estoquista, faturista: Faturista):
        self.estoquista = estoquista
        self.faturista = faturista

    def vender(self):
        self.estoquista.baixar_estoque()
        self.faturista.faturar()

