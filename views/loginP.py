import flet as ft

class LoginView(ft.Column):
    def __init__(self, cambiar_vista):
        super().__init__(expand=True)

        self.controls = [
            ft.Container(
                expand=True,
                width=float("inf"),
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "Iniciar Sesión",
                            size=30,
                            weight="bold",
                            color="#ff4081"
                        ),

                        ft.TextField(
                            label="Usuario",
                            prefix_icon=ft.Icons.PERSON
                        ),

                        ft.TextField(
                            label="Contraseña",
                            prefix_icon=ft.Icons.LOCK,
                            password=True,
                            can_reveal_password=True
                        ),

                        ft.ElevatedButton(
                            "Ingresar",
                            bgcolor="#ff4081",
                            color="white",
                            width=200,
                            on_click=lambda e: cambiar_vista("admin")
                        ),

                        ft.TextButton(
                            "¿No tienes cuenta? Regístrate",
                            style=ft.ButtonStyle(
                                color="#ff4081" 
                            ),
                            on_click=lambda e: cambiar_vista("register")
                        )
                    ]
                )
            )
        ]