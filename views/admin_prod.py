import flet as ft

class AdminProductosView(ft.Column):
    def __init__(self, controlador, cambiar_vista):
        super().__init__(expand=True, spacing=10)

        self.controlador = controlador
        self.cambiar_vista = cambiar_vista

        self.controls = [
            self.top_bar(),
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
                    ft.IconButton(icon=ft.Icons.MENU, icon_color="#ff4081"),
                    ft.Container(
                        width=40,
                        height=40,
                        border_radius=20,
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        content=ft.Image(src="xdxdxdxddxd.jpg", fit="cover")
                    )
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
                            ft.Image(src=producto["imagen"], height=100),
                            ft.Text(producto["nombre"], color="white", weight="bold"),
                            ft.Text(f"${producto['precio']}", color="#ff4081", weight="bold"),

                            ft.Row(
                                alignment=ft.MainAxisAlignment.END,
                                controls=[
                                    ft.IconButton(
                                        icon=ft.Icons.EDIT,
                                        icon_color="#ffd54f" 
                                    ),
                                    ft.IconButton(
                                        icon=ft.Icons.CLOSE,
                                        icon_color="#e11414"  
                                    ),
                                ]
                            )
                        ]
                    )
                )
            )

        grid.controls.append(
            ft.Container(
                bgcolor="#9cc7df",
                border_radius=15,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Icon(ft.Icons.ADD, size=40, color="white")
                    ]
                ),
                on_click=lambda e: self.cambiar_vista("agregar_producto")
            )
        )

        return grid