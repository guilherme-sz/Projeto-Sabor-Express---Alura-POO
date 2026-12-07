
"""Módulo responsável por executar operações com restaurantes."""

from modelos.restaurante import Restaurante

restaurante_praca = Restaurante('Praça', 'Gourmet')

restaurante_praca.receber_avaliacao('Guilherme', 5)
restaurante_praca.receber_avaliacao('Laís', 4)
restaurante_praca.receber_avaliacao('Emy', 2)

restaurante_praca.alternar_estado()


def main():
    """Lista os restaurantes cadastrados."""
    Restaurante.listar_restaurantes()


if __name__ == '__main__':
    main()