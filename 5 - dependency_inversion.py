from abc import ABC, abstractmethod


class EstoqueInterface(ABC):
    @abstractmethod
    def baixar_estoque(self, is_produto, quantidade):
        pass


class Estoque(EstoqueInterface):
    def baixar_estoque(self, is_produto, quantidade):
        print(f"Baixando o estoque do produto {is_produto} com a quantidade {quantidade}...")


class EstoqueComNovasRegras(EstoqueInterface):
    def baixar_estoque(self, is_produto, quantidade):
        print(f"Baixando o estoque com a nova regra de negocio para o produto {is_produto} com a quantidade {quantidade}...")


class Vendedora:
    estoque_interface: EstoqueInterface

    def __init__(self, estoque_interface: EstoqueInterface) -> None:
        super().__init__()
        self.estoque_interface = estoque_interface

    def vender(self):
        print("Vendendo.")

        self.estoque_interface.baixar_estoque(123, 10)


estoque_interface: EstoqueInterface = Estoque()
venderora = Vendedora(estoque_interface)
venderora.vender()


estoque_interface2: EstoqueInterface = EstoqueComNovasRegras()
venderora2 = Vendedora(estoque_interface2)
venderora2.vender()
