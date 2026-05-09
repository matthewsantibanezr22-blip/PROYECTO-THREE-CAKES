import flet as ft

class GananciasView(ft.Column):
    def __init__(self, controller, cambiar_vista):
        super().__init__(expand=True)

        self.controller = controller
        self.cambiar_vista = cambiar_vista

        #DROPDOWN
        self.dropdown_mes = ft.Dropdown(
            width=220,
            hint_text="Selecciona un mes",
            options=[
                ft.dropdown.Option("Enero"),
                ft.dropdown.Option("Febrero"),
                ft.dropdown.Option("Marzo"),
                ft.dropdown.Option("Abril"),
                ft.dropdown.Option("Mayo"),
                ft.dropdown.Option("Junio"),
                ft.dropdown.Option("Julio"),
                ft.dropdown.Option("Agosto"),
                ft.dropdown.Option("Septiembre"),
                ft.dropdown.Option("Octubre"),
                ft.dropdown.Option("Noviembre"),
                ft.dropdown.Option("Diciembre"),
            ],
            border_radius=20,
            filled=True,
            bgcolor="#eeeeee",
            content_padding=10
        )

        #RESULTADOS
        self.resultados = ft.Column(
            visible=False,
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=5,
            controls=[
                ft.Text("Ventas:", size=22, weight="bold", color="black"),
                ft.Text("Costo:", size=22, weight="bold", color="black"),
                ft.Text("Ganancias:", size=22, weight="bold", color="black"),
            ]
        )

        self.controls = [
            self.top_bar(),

            ft.Container(
                expand=True,
                alignment=ft.Alignment(0, 0),  #centro REAL
                content=ft.Column(
                    spacing=12,  #espacio controlado (sin exageraciones)
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[

                        #TÍTULO
                        ft.Text(
                            "Ganancias mensuales",
                            size=28,
                            weight="bold",
                            color="black"
                        ),

                        #DROPDOWN CENTRADO (SIN expand)
                        ft.Container(
                            alignment=ft.Alignment(0, 0),
                            content=self.dropdown_mes
                        ),

                        #BOTÓN
                        ft.ElevatedButton(
                            "Calcular ganancias",
                            bgcolor="#ff4081",
                            color="white",
                            width=200,
                            on_click=self.mostrar_resultados
                        ),

                        #RESULTADOS
                        self.resultados
                    ]
                )
            )
        ]

    #TOP BAR
    def top_bar(self):
        return ft.Container(
            padding=ft.padding.symmetric(horizontal=10),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.MENU,
                        icon_color="#ff4081",
                        on_click=lambda e: self.controller.abrir_drawer()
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

    def mostrar_resultados(self, e):
        if self.dropdown_mes.value:
            self.resultados.visible = True
            self.update()