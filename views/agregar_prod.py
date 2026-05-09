import flet as ft

class AgregarProductoView(ft.Column):
    def __init__(self, controlador, cambiar_vista):
        super().__init__(expand=True)

        self.controlador = controlador
        self.cambiar_vista = cambiar_vista

        self.controls = [
            self.top_bar(),

            ft.Container(
                expand=True,
                alignment=ft.Alignment(0, 0),
                content=self.formulario()
            )
        ]

    def top_bar(self):
        return ft.Container(
            padding=ft.padding.symmetric(horizontal=10),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.IconButton(icon=ft.Icons.MENU, icon_color="#ff4081"),
                    ft.Container(
                        width=40,
                        height=40,
                        border_radius=20,
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        content=ft.Image(src="xdxdxdxddxd.jpg")
                    )
                ]
            )
        )

    def formulario(self):
        nombre = ft.TextField(label="Nombre")
        clave = ft.TextField(label="Clave")
        costo = ft.TextField(label="Costo")
        precio = ft.TextField(label="Precio")

        img = ft.TextField(label="Ruta de la imagen")

        preview = ft.Image(
            src="", 
            width=120,
            height=120,
            fit="cover",
            visible=False
        )

        def actualizar_preview(e):
            if img.value:
                preview.src = img.value
                preview.visible = True
                self.update()

        img.on_change = actualizar_preview

        def registrar(e):
            nuevo = {
                "nombre": nombre.value,
                "precio": float(precio.value) if precio.value else 0,
                "imagen": img.value if img.value else "default.jpg"
            }

            self.controlador["productos"].append(nuevo)
            self.cambiar_vista("admin_productos")

        return ft.Column(
            width=300,
            spacing=15,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[

                ft.Text(
                    "Agregar producto",
                    size=28,
                    weight="bold",
                    color="black"
                ),

                nombre,
                clave,
                costo,
                precio,
                img,
                preview,

                ft.ElevatedButton(
                    "Registrar producto",
                    bgcolor="#ff4081",
                    color="white",
                    width=200,
                    on_click=registrar
                )
            ]
        )