# PROJETO 05 — Galeria de Alunos
# Autor: Professor Ricardo Rodrigues Lima
# Linguagem: Python 3 + Flet

import flet as ft

# Lista de alunos com nome, curso e URL da imagem
alunos = [
    {"nome": "João Atualmente", "curso": "Boxeador", "imagem": r"__pycache__\templates\joao.png"},
    {"nome": "Ana Silva", "curso": "Medicina", "imagem": "https://i.pravatar.cc/150?img=2"},
    {"nome": "Alex Poatan", "curso": "Campeão Mundial", "imagem": r"__pycache__\templates\alex.jpeg"},
    {"nome": "Ricardo Oliveira", "curso": "Programador", "imagem": r"__pycache__\templates\147922620.jpeg"},
    {"nome": "Victor Amador em ufc", "curso": "mamador de ufc", "imagem": r"__pycache__\templates\211041127.jpeg"},
    {"nome": "João no Futuro", "curso": "Campeão Mundial de Boxe", "imagem": r"__pycache__\templates\miketyson.jpg"},
    
]

def main(page: ft.Page):
    page.title = "Galeria de Alunos"
    page.scroll = "auto"
    page.vertical_alignment="center"
    page.horizontal_alignment="center"
    # Layout de cartões
    cartões = []

    for aluno in alunos:
        card = ft.Card(
            content=ft.Column(
                [
                    ft.Image(src=aluno["imagem"], width=150, height=150),
                    ft.Text(aluno["nome"], size=18, weight="bold"),
                    ft.Text(aluno["curso"], size=14, color="grey"),
                ],
                alignment="center",
            ),
            width=180,
            elevation=5,
            margin=10,
            
        )
        cartões.append(card)

    # Adiciona os cartões em um grid responsivo
    page.add(
        ft.Row(
            cartões,
            alignment="center"
        )
    )

ft.app(target=main)