class CalculaImposto:
    def __init__(self, valor) -> None:
        self.valor = valor

    def calcular(self):
        return self.valor * 1.2


class CalculaImpostoDeValoresMaioresQueCem(CalculaImposto):
    """
    Não precisa do init pois estamos herdando da classe pai.
    """
    def calcular(self):
        if self.valor > 100:
            return self.valor * 1.3
        # Se nao, retorna o valor original da class CalculaImposto
        return super().calcular()


calcular_imposto = CalculaImposto(100)
assert calcular_imposto.calcular() == 120
print(calcular_imposto.calcular())

calcular_imposto_2 = CalculaImpostoDeValoresMaioresQueCem(100)
assert calcular_imposto_2.calcular() == 120
print(calcular_imposto_2.calcular())

calcular_imposto_3 = CalculaImpostoDeValoresMaioresQueCem(101)
assert calcular_imposto_3.calcular() == 131.30
print(calcular_imposto_3.calcular())