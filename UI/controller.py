import flet as ft


class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model
        self._artist_map = {}

    def fillDDCountries(self, dd: ft.Dropdown):
        countries = self._model.getAllCountries()
        for c in countries:
            dd.options.append(ft.dropdown.Option(text=c))

    def handle_crea_grafo(self, e):
        valore = self._view._txt_min_tracks.value
        try:
            valore = int(valore)
        except ValueError:
            self._view.create_alert("Inserire un numero intero")
            return

        if valore <= 0:
            self._view.create_alert("Inserire un numero positivo")
            return

        country=self._view._dd_country.value

        if country is None:
            self._view.create_alert("Seleziona uno stato")
            return
        self._model.creaGrafo(country, valore)
        n, m = self._model.getGraphDetails()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Grafo correttamente creato! "
                    f"Il grafo è costituito di {n} nodi e {m} archi")
        )
        self._view.update_page()

    def handle_cerca_percorso(self, e):
        pass
