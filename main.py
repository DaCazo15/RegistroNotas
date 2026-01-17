import flet as ft
from openpyxl import Workbook
from datetime import datetime
from createFile import create_rout
import os
import sys
print(sys.executable)

carpeta = create_rout()
carpeta.mkdir(parents=True, exist_ok=True)

def main(page: ft.Page):
    page.title = "Mr.Notas"
    page.bgcolor = ft.Colors.BLUE_GREY_800
    page.window.width = 400
    page.window.height = 650
    page.window.resizable=False
    page.padding = ft.Padding(left=10, right=10, top=20, bottom=20)
    page.horizontal_alignment = "center"
    imagen_src = './logo.png'

    def eliminar_si_existe(file):
        if os.path.exists(file): os.remove(file)

    def limpiar():
        campo_nombre.value = ""
        campo_apellido.value = ""
        campo_nota.value = ""
        page.update()

    def limpiar_tabla():
        Tabla_datos.rows.clear()
        page.update()
    
    def guardar_excel():
        if len(Tabla_datos.rows) > 0:
            wb= Workbook()
            ws = wb.active
            ws.title = "Notas"
            ws.append(["ID", "Nombre", "Apellido", "Nota"])
            for row in Tabla_datos.rows:
                ws.append([cell.content.value for cell in row.cells])

            fecha_actual = datetime.now().strftime("%Y-%m-%d")
            nombre_archivo = f"notas_{fecha_actual}.xlsx"

            # Construir la ruta completa
            ruta_completa = os.path.join(carpeta, nombre_archivo)
            eliminar_si_existe(ruta_completa)

            wb.save(ruta_completa)
            limpiar_tabla()
            print(f"Archivo guardado en: {ruta_completa}")

    def agregar_nota(e):
        if campo_nombre.value != "" and campo_apellido.value != "" and campo_nota.value != "":
            nota = ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(len(Tabla_datos.rows) + 1)),
                    ft.DataCell(ft.Text(campo_nombre.value)),
                    ft.DataCell(ft.Text(campo_apellido.value)),
                    ft.DataCell(ft.Text(campo_nota.value)),
                ]
            )
            Tabla_datos.rows.append(nota)
            limpiar()
            page.update()
    
    logo = ft.Image(
        src=imagen_src,
        width=80, height=80,
        fit="contain"
    )

    titulo = ft.Text("Registro de Notas", size=30, weight=ft.FontWeight.BOLD)
    campo_nombre = ft.TextField(
        label="Nombre", 
        hint_text="Ingrese una nota", 
        border_radius=ft.BorderRadius.all(25),
        color=ft.Colors.BLACK,
        bgcolor=ft.Colors.BLUE_GREY_50,
    )
    campo_apellido = ft.TextField(
        label="Apellido", 
        hint_text="Ingrese una nota",
        border_radius=ft.BorderRadius.all(25),
        color=ft.Colors.BLACK,
        bgcolor=ft.Colors.BLUE_GREY_50,
    )
    campo_nota = ft.TextField(
        label="Nota",
        hint_text="Ingrese una nota",
        keyboard_type=ft.KeyboardType.NUMBER, 
        input_filter=ft.InputFilter(
            allow=True, 
            regex_string=r"[0-9]", 
            replacement_string=""
        ),
        color=ft.Colors.BLACK,
        border_radius=ft.BorderRadius.all(25),
        bgcolor=ft.Colors.BLUE_GREY_50
    )
    agregar = ft.Button("Agregar", bgcolor=ft.Colors.BLUE_600, color=ft.Colors.WHITE, on_click=agregar_nota)
    guardar = ft.Button(
        "Guardar", 
        bgcolor= ft.Colors.GREEN_600, 
        color=ft.Colors.WHITE, 
        on_click=guardar_excel
    )
    contenedor_btn = ft.Row([agregar, guardar], spacing=10, alignment="center")

    form = ft.Column(
        [logo, titulo, campo_nombre, campo_apellido, campo_nota, contenedor_btn], 
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )

    Tabla_datos = ft.DataTable(
        width=380,
        bgcolor= ft.Colors.BLUE_GREY_700,
        border_radius= ft.BorderRadius.all(25),
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Nombre")),
            ft.DataColumn(ft.Text("Apellido")),
            ft.DataColumn(ft.Text("Nota")),
        ],
        rows=[]
    )

    page.add(
        ft.Column(
            [form, Tabla_datos],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            expand=True,
            scroll=ft.ScrollMode.ADAPTIVE,
        )
    )

ft.run(main, assets_dir="assets")
