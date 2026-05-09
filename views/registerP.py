import flet as ft

class RegisterView(ft.Column):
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
                            "Crear Cuenta",
                            size=30,
                            weight="bold",
                            color="#ff4081"
                        ),

                        ft.TextField(
                            label="Usuario",
                            prefix_icon=ft.Icons.PERSON
                        ),

                        ft.TextField(
                            label="Correo Electrónico",
                            prefix_icon=ft.Icons.EMAIL
                        ),

                        ft.TextField(
                            label="Contraseña",
                            prefix_icon=ft.Icons.LOCK,
                            password=True,
                            can_reveal_password=True
                        ),

                        ft.ElevatedButton(
                            "Registrarse",
                            bgcolor="#ff4081",
                            color="white",
                            width=200
                        ),

                        ft.TextButton(
                            "¿Ya tienes cuenta? Inicia sesión",
                            style=ft.ButtonStyle(
                            color="#ff4081"
                        ),
                        on_click=lambda e: cambiar_vista("login")
                        )
                    ]
                )
            )
        ]