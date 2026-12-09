
"""Módulo responsável por executar operações com restaurantes."""

from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebidas 
from modelos.cardapio.prato import Prato

restaurante_praca = Restaurante('Praça', 'Gourmet')

bebida_suco = Bebidas('Suco de Melancia', 1.99, 'grande')
prato_paozinho = Prato('Pãozinho', 4.99, 'O melhor pão da cidade')
bebida_suco.aplicar_desconto()
prato_paozinho.aplicar_desconto()

restaurante_praca.adicionar_no_cardapio(bebida_suco)
restaurante_praca.adicionar_no_cardapio(prato_paozinho)

def main():
    restaurante_praca.exibir_cadapio

if __name__ == '__main__':
    main()