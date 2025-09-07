import flet as ft

# ====== FUNCION PRINCIPAL DE LA APP ======
def main(page: ft.Page):
    # ---- Configuracion de la ventana ----
    page.title = "App de Saludo y Despedida"  # Titulo de la ventana
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER  # Centrar contenido en horizontal
    page.vertical_alignment = ft.MainAxisAlignment.CENTER     # Centrar contenido en vertical
    page.theme_mode = ft.ThemeMode.LIGHT                      # Tema claro
    page.bgcolor = "#E0F802"                                  # Color de fondo (azul muy claro)

    # --- Texto inicial que mostrar谩 los mensajes ---
    mensaje = ft.Text(
        value="Presiona un boton",
        size=24,                      # Tamaño de fuente
        weight=ft.FontWeight.BOLD,   # Negritas
        color="black"                # Color inicial del texto
    )

    # ====== FUNCIONES QUE CAMBIAN EL TEXTO ======
    def saludar(e):  # Cuando se presiona el boton Saludar
        mensaje.value = "Hola!😀✌️ Bienvenido a la app"
        mensaje.color = "#00DD00"   # Verde
        page.update()               # Actualiza la UI

    def despedir(e):  # Cuando se presiona el boton Despedirse
        mensaje.value = "Adios!😁🖐️ Que tengas un gran dia"
        mensaje.color = "#FF4400"  # Naranja
        page.update()               # Actualiza la UI

    # ====== BOTONES ======
    # Boton para saludar
    btn_saludo = ft.ElevatedButton(
        text="Saludar",                          # Texto en el boton
        icon=ft.Icons.SENTIMENT_SATISFIED,       # Icono de carita feliz
        style=ft.ButtonStyle(                    # Estilo visual del boton
            bgcolor={"":" #4CAF50"},             # Fondo verde
            color={"":"red"},                  # Texto blanco
            padding=20,                          # Espaciado interno
            shape=ft.RoundedRectangleBorder(radius=15)  # Bordes redondeados
        ),
        on_click=saludar                         # Accion al hacer clic
    )

    # Boton para despedirse
    btn_despedida = ft.ElevatedButton(
        text="Despedirse",                       # Texto en el boton
        icon=ft.Icons.WAVING_HAND,               # Icono de mano saludando
        style=ft.ButtonStyle(
            bgcolor={"":" #FF5722"},             # Fondo naranja
            color={"":"red"},                  # Texto blanco
            padding=20,
            shape=ft.RoundedRectangleBorder(radius=15)
        ),
        on_click=despedir                        # Accion al hacer clic
    )

    # ====== LAYOUT DE LA PAGINA ======
    # Se agrega primero el texto y despues los botones en fila
    page.add(
        mensaje,         # Texto principal
        ft.Row(
            [btn_saludo, btn_despedida],  # Los dos botones
            alignment=ft.MainAxisAlignment.CENTER,  # Centrar los botones
            spacing=30                               # Espacio entre botones
        )
    )

# ====== INICIO DE LA APP ======
ft.app(target=main)