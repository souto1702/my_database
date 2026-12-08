from functions_db import insert_db, delete_db, update_db, value_exists
import logging

logging.basicConfig(level=logging.INFO)

lista_de_compras = []

lista_compras = [
    "Arroz",
    "Feijão",
    "Macarrão",
    "Molho de tomate",
    "Óleo",
    "Açúcar",
    "Sal",
    "Café",
    "Leite",
    "Pão",
    "Queijo",
    "Presunto",
    "Frango",
    "Carne bovina",
    "Batata",
    "Cenoura",
    "Tomate",
    "Alface",
    "Banana",
    "Maçã",
    "Detergente",
    "Sabão em pó",
    "Amaciante",
    "Papel higiênico",
    "Creme dental"
]

new_lista_compras = insert_db(lista_de_compras, lista_compras)
insert_db(new_lista_compras, "Chocolate")
print(new_lista_compras)

lista_aleatoria = [
    "Notebook",
    "Caneta",
    "Caderno",
    "Fone de ouvido",
    "Carregador",
    "Mochila",
    "Garrafa térmica",
    "Mouse",
    "Teclado",
    "Luminária",
    "Chocolate",
    "Biscoito",
    "Suco de laranja",
    "Camiseta",
    "Meias"
]
new_lista_compras = insert_db(new_lista_compras, lista_aleatoria)
print(new_lista_compras)

delete_db(new_lista_compras, "Cacau")
print(new_lista_compras)

update_db(new_lista_compras, "Camiseta", "Blusa")
print(new_lista_compras)

print(value_exists(new_lista_compras, "Cachorro"))
