import flet as ft

class CartView(ft.Column):
    def __init__(self, controlador, cambiar_vista):
        super().__init__(expand=True)

        self.cambiar_vista = cambiar_vista 

        carrito = controlador["carrito"]
        total = sum(p["precio"] for p in carrito)

        self.controls = [
            self.top_bar(),

            ft.Container(
                expand=True,
                width=float("inf"),
                content=self.contenido(carrito, total)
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

    def contenido(self, carrito, total):
        if not carrito:
            return ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, size=80, color="pink"),
                    ft.Text("Carrito de compra vacío...", size=20)
                ]
            )
        else:
            return ft.Column(
                expand=True,
                controls=[
                    ft.ListView(
                        expand=True,
                        controls=[
                            ft.Text(p["nombre"], size=18)
                            for p in carrito
                        ]
                    ),
                    ft.Container(
                        padding=10,
                        content=ft.Text(f"Total a pagar: ${total}", size=20)
                    )
                ]
            )