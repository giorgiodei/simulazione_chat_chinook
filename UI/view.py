import flet as ft


class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._controller = None

        self._dd_country = ft.Dropdown(label="Paese", width=250)
        self._txt_min_tracks = ft.TextField(label="Minimo acquisti", value="2", width=170)

        self._btn_graph = ft.ElevatedButton(text="Crea grafo", on_click=None)

        self._dd_artist = ft.Dropdown(label="Artista di partenza", width=420)
        self._btn_path = ft.ElevatedButton(text="Cerca percorso", on_click=None)

        self.txt_result = ft.ListView(expand=True, spacing=5, auto_scroll=False)

    def set_controller(self, controller):
        self._controller = controller

    def load_interface(self):
        self._page.title = "TdP - Simulazione Chinook"
        self._page.scroll = "adaptive"
        self._btn_graph.on_click = self._controller.handle_crea_grafo
        self._btn_path.on_click = self._controller.handle_cerca_percorso

        self._controller.fillDDCountries(self._dd_country)

        self._page.add(
            ft.Text("Simulazione TdP - Chinook", size=24, weight=ft.FontWeight.BOLD),
            ft.Text("Punto 1 - Creazione grafo"),
            ft.Row([self._dd_country, self._txt_min_tracks, self._btn_graph]),
            ft.Divider(),
            ft.Text("Punto 2 - Ricorsione"),
            ft.Row([self._dd_artist, self._btn_path]),
            ft.Divider(),
            self.txt_result,
        )
        self.update_page()

    def update_page(self):
        self._page.update()

    def create_alert(self, message):
        self._page.snack_bar = ft.SnackBar(ft.Text(message))
        self._page.snack_bar.open = True
        self.update_page()
