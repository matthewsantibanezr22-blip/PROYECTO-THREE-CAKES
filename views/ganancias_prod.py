import flet as ft

class GananciasProductoView(ft.Column):
    def __init__(self, controlador, cambiar_vista):
        super().__init__(expand=True)

        self.cambiar_vista = cambiar_vista

        #inputs y resultados
        self.input_clave = ft.TextField(
            hint_text="Clave del producto",
            width=250,
            text_align=ft.TextAlign.CENTER
        )

        self.resultado = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=5
        )

        self.controls = [
            self.top_bar(),

            ft.Container(
                expand=True,
                width=float("inf"),
                alignment=ft.Alignment(0, 0),
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=15,
                    controls=[
                        ft.Text(
                            "Ganancias por producto",
                            size=28,
                            weight="bold",
                            color="black"
                        ),

                        self.input_clave,

                        ft.ElevatedButton(
                            "Calcular ganancias",
                            bgcolor="#ff4081",
                            color="white",
                            on_click=self.calcular
                        ),

                        self.resultado
                    ]
                )
            )
        ]

    def calcular(self, e):
        #simulación simple (luego lo hacemos real)
        self.resultado.controls.clear()

        self.resultado.controls.extend([
            ft.Text("Ventas:", size=20, color="black", weight="bold"),
            ft.Text("Costo:", size=20, color="black", weight="bold"),
            ft.Text("Ganancias:", size=20, color="black", weight="bold"),
        ])

        self.update()

    #TOP BAR
    def top_bar(self):
        return ft.Container(
            padding=ft.padding.symmetric(horizontal=10),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.MENU,
                        icon_color="#ff4081"
                    ),
                    ft.Container(
                        width=40,
                        height=40,
                        border_radius=20,
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        content=ft.Image(
                            src="xdxdxdxddxd.jpg",
                            fit="cover"
                        )
                    )
                ]
            )
        )