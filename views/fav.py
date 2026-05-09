import flet as ft

class FavoritesView(ft.Column):
    def __init__(self, controlador, cambiar_vista):
        super().__init__(expand=True)

        self.cambiar_vista = cambiar_vista 

        favoritos = controlador["favoritos"]

        self.controls = [
            self.top_bar(),

            ft.Container(
                expand=True,
                width=float("inf"),
                content=self.contenido(favoritos)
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
                        ),
                        on_click=lambda e: self.cambiar_vista("login") 
                    )
                ]
            )
        )

    def contenido(self, favoritos):
        if not favoritos:
            return ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.FAVORITE_BORDER, size=80, color="pink"),
                    ft.Text("Aún no tienes postres favoritos...", size=20)
                ]
            )
        else:
            return ft.ListView(
                expand=True,
                controls=[
                    ft.Text(p["nombre"], size=18)
                    for p in favoritos
                ]
            )