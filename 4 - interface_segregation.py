from abc import ABC, abstractmethod


class CobradoraInterface(ABC):
    @abstractmethod
    def cobrar(self):
        pass


class VendedoraInterface(ABC):
    @abstractmethod
    def aplicar_desconto_na_venda(self):
        pass
    @abstractmethod
    def vender(self):
        pass


class FaturistaInterface(ABC):
    @abstractmethod
    def faturar(self):
        pass


class Vendedora(VendedoraInterface):
    def vender(self):
        print("Estou vendendo alguma coisa.")

    def aplicar_desconto_na_venda(self):
        print("Estou aplicando desconto na venda.")


class Cobradora(CobradoraInterface):
    def cobrar(self):
        print("Estou cobrando.")


class Faturista(FaturistaInterface):
    def faturar(self):
        print("Estou faturando.")


vendedora = Vendedora()
vendedora.vender()
vendedora.aplicar_desconto_na_venda()