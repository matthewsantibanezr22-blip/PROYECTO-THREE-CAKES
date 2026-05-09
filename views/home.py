import flet as ft

class HomeView(ft.Column):
    def __init__(self, controller, controlador, cambiar_vista):
        super().__init__(expand=True, spacing=10)

        self.controller = controller
        self.controlador = controlador
        self.cambiar_vista = cambiar_vista

        self.controls = [
            self.top_bar(),
            self.header(),
            self.buscador(),
            ft.Container(
                expand=True,
                content=self.grid_productos()
            )
        ]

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
                        content=ft.Image(src="xdxdxdxddxd.jpg", fit="cover"),
                        on_click=lambda e: self.cambiar_vista("login")
                    )
                ]
            )
        )

    def header(self):
        return ft.Container(
            padding=ft.padding.symmetric(horizontal=10),
            content=ft.Column(
                spacing=0,
                controls=[
                    ft.Text("Encuentra el mejor", size=29, weight="bold", color="#ff4081"),
                    ft.Text("postre para ti.", size=29, weight="bold", color="#ff4081"),
                ]
            )
        )

    def buscador(self):
        return ft.Container(
            padding=ft.padding.only(left=10, right=10, top=10),
            content=ft.TextField(
                hint_text="Buscar...",
                prefix_icon=ft.Icons.SEARCH,
                border_radius=20,
                filled=True,
                bgcolor="#eeeeee",
                expand=True
            )
        )

    def grid_productos(self):
        grid = ft.GridView(
            expand=True,
            runs_count=2,
            spacing=10,
            run_spacing=10,
            padding=10,
            child_aspect_ratio=0.87
        )

        for producto in self.controlador["productos"]:
            grid.controls.append(
                ft.Container(
                    bgcolor="#b4b4b4",
                    border_radius=15,
                    padding=10,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Container(
                                border_radius=15,
                                clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                on_click=lambda e, p=producto: self.abrir_producto(p),
                                content=ft.Image(
                                    src=producto["imagen"],
                                    height=100,
                                    fit="cover"
                                )
                            ),
                            ft.Text(producto["nombre"], color="white", weight="bold"),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(f"${producto['precio']}", color="#ff4081", weight="bold"),
                                    ft.Row(
                                        spacing=2,
                                        controls=[
                                            ft.Icon(ft.Icons.STAR, color="yellow", size=16),
                                            ft.Icon(ft.Icons.STAR, color="yellow", size=16),
                                            ft.Icon(ft.Icons.STAR, color="yellow", size=16),
                                            ft.Icon(ft.Icons.STAR, color="yellow", size=16),
                                            ft.Icon(ft.Icons.STAR_HALF, color="yellow", size=16),
                                        ]
                                    )
                                ]
                            ),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.END,
                                controls=[
                                    ft.IconButton(icon=ft.Icons.FAVORITE, icon_color="#e11414", icon_size=18),
                                    ft.IconButton(icon=ft.Icons.SHOPPING_BAG, icon_color="#11c66f", icon_size=18),
                                ]
                            )
                        ]
                    )
                )
            )

        return grid

    def abrir_producto(self, producto):
        dialog = ft.AlertDialog(
            title=ft.Text(producto["nombre"]),
            content=ft.Column([
                ft.Image(src=producto["imagen"]),
                ft.Text(f"${producto['precio']}")
            ]),
            actions=[
                ft.TextButton("Favorito", on_click=lambda e: self.agregar_favorito(producto)),
                ft.TextButton("Agregar al carrito", on_click=lambda e: self.agregar_carrito(producto))
            ]
        )

        self.page.dialog = dialog
        dialog.open = True
        self.page.update()

    def agregar_favorito(self, producto):
        if producto not in self.controlador["favoritos"]:
            self.controlador["favoritos"].append(producto)

    def agregar_carrito(self, producto):
        self.controlador["carrito"].append(producto)