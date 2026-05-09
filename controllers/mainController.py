import flet as ft

from views.home import HomeView
from views.fav import FavoritesView
from views.cart import CartView
from views.loginP import LoginView
from views.registerP import RegisterView
from views.admin import AdminView
from views.ganancias import GananciasView
from views.ganancias_prod import GananciasProductoView
from views.admin_prod import AdminProductosView
from views.agregar_prod import AgregarProductoView


class MainController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Three Cakes"
        self.page.bgcolor = "#f5f5f5"

        self.controlador = {
            "carrito": [],
            "favoritos": [],
            "productos": [
                {"nombre": "Cheesecake", "precio": 5.90, "imagen": "merme.jpg"},
                {"nombre": "Cheesecake Simple", "precio": 4.90, "imagen": "cheesssss.jpg"},
                {"nombre": "Red Velvet", "precio": 7.90, "imagen": "redddddd.jfif"},
                {"nombre": "Pastel de Chocolate", "precio": 6.90, "imagen": "pastelllll.jpg"},
            ]
        }

        self.content = ft.Column(expand=True)

        self.ADMIN_VISTAS = [
            "admin",
            "ganancias",
            "ganancias_producto",
            "admin_productos",
            "agregar_producto"
        ]

        self.drawer = None
        self.blur_bg = None  # fondo con blur

        self.crear_app()

    # ABRIR DRAWER CON BLUR
    def abrir_drawer(self):
        if self.drawer:
            return

        # FONDO OSCURO + BLUR
        self.blur_bg = ft.Container(
            expand=True,
            bgcolor=ft.Colors.with_opacity(0.3, "black"),
            blur=10,
            on_click=lambda e: self.cerrar_drawer()  # click fuera = cerrar
        )

        # DRAWER
        self.drawer = ft.Container(
            width=250,
            height=self.page.height,
            bgcolor="#ff4081",
            right=0,
            top=0,
            padding=20,
            content=ft.Column(
                spacing=20,
                controls=[

                    # HEADER
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(
                                "Opciones",
                                size=20,
                                weight="bold",
                                color="white"
                            ),
                            ft.IconButton(
                                icon=ft.Icons.CLOSE,
                                icon_color="white",
                                on_click=lambda e: self.cerrar_drawer()
                            )
                        ]
                    ),

                    # BOTÓN
                    ft.TextButton(
                        "Cerrar sesión",
                        style=ft.ButtonStyle(color="white"),
                        on_click=lambda e: self.cerrar_drawer_y_home()
                    )
                ]
            )
        )

        #ORDEN IMPORTA (blur primero, luego drawer)
        self.page.overlay.append(self.blur_bg)
        self.page.overlay.append(self.drawer)

        self.page.update()

    #CERRAR DRAWER (CORREGIDO)
    def cerrar_drawer(self):
        if self.drawer and self.drawer in self.page.overlay:
            self.page.overlay.remove(self.drawer)
            self.drawer = None

        if self.blur_bg and self.blur_bg in self.page.overlay:
            self.page.overlay.remove(self.blur_bg)
            self.blur_bg = None

        self.page.update()
        #QUITADO: self.cambiar_vista("home")
    def cerrar_drawer_y_home(self):
        self.cerrar_drawer()
        self.cambiar_vista("home")
    #NAVBAR
    def crear_navbar(self, vista):

        if vista in ["login", "register"]:
            return ft.Container(
                bgcolor="#ff4081",
                height=60,
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.LOGOUT,
                            icon_color="white",
                            on_click=lambda e: self.cambiar_vista("home")
                        ),
                    ]
                )
            )

        elif vista in self.ADMIN_VISTAS:
            return ft.Container(
                bgcolor="#ff4081",
                height=60,
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.ADMIN_PANEL_SETTINGS,
                            icon_color="white",
                            on_click=lambda e: self.cambiar_vista("admin")
                        ),
                    ]
                )
            )

        else:
            return ft.Container(
                bgcolor="#ff4081",
                height=60,
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_AROUND,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.HOME,
                            icon_color="white",
                            on_click=lambda e: self.cambiar_vista("home")
                        ),
                        ft.IconButton(
                            icon=ft.Icons.FAVORITE,
                            icon_color="white",
                            on_click=lambda e: self.cambiar_vista("favoritos")
                        ),
                        ft.IconButton(
                            icon=ft.Icons.SHOPPING_BAG,
                            icon_color="white",
                            on_click=lambda e: self.cambiar_vista("carrito")
                        ),
                    ]
                )
            )

    #CAMBIO DE VISTA
    def cambiar_vista(self, vista):
        self.content.controls.clear()

        if vista == "home":
            vista_actual = HomeView(self, self.controlador, self.cambiar_vista)
        elif vista == "favoritos":
            vista_actual = FavoritesView(self.controlador, self.cambiar_vista)
        elif vista == "carrito":
            vista_actual = CartView(self.controlador, self.cambiar_vista)
        elif vista == "login":
            vista_actual = LoginView(self.cambiar_vista)
        elif vista == "register":
            vista_actual = RegisterView(self.cambiar_vista)
        elif vista == "admin":
            vista_actual = AdminView(self.controlador, self.cambiar_vista)
        elif vista == "ganancias":
            vista_actual = GananciasView(self, self.cambiar_vista)
        elif vista == "ganancias_producto":
            vista_actual = GananciasProductoView(self.controlador, self.cambiar_vista)
        elif vista == "admin_productos":
            vista_actual = AdminProductosView(self.controlador, self.cambiar_vista)
        elif vista == "agregar_producto":
            vista_actual = AgregarProductoView(self.controlador, self.cambiar_vista)
        else:
            vista_actual = ft.Text("Vista no encontrada")

        self.content.controls.append(
            ft.Container(expand=True, content=vista_actual)
        )

        self.app_view.content.controls[1] = self.crear_navbar(vista)

        self.page.update()

    #APP
    def crear_app(self):
        self.app_view = ft.Container(
            width=390,
            height=800,
            bgcolor="#f5f5f5",
            border_radius=20,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=ft.Column(
                expand=True,
                controls=[
                    self.content,
                    self.crear_navbar("home")
                ]
            )
        )

        self.page.add(
            ft.Row(
                expand=True,
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[self.app_view]
            )
        )

        self.cambiar_vista("home")