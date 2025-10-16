class CalcularDesconto:
    def __init__(self, valor):
        self.valor = valor

    def aplicar_desconto(self, desconto):
        if desconto <= 0 or desconto > 100:
            return self.valor
        return self.valor * (100 - desconto) / 100


class CalculaDescontoEspecial(CalcularDesconto):
    def aplicar_desconto(self, desconto):
        if 0 < desconto <= 100:
            percentual = 100 - desconto
            return self.valor * percentual / 100
        return self.valor


calcular_desconto = CalculaDescontoEspecial(100)
assert calcular_desconto.aplicar_desconto(10) == 90
print(calcular_desconto.aplicar_desconto(10))
