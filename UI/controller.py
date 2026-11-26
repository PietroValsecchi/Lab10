import flet as ft
from UI.view import View
from model.model import Model
from UI.alert import AlertManager


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model
        self._alert = AlertManager(self._view.page)

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        valore = self._view.importo_medio_minimo.value
        try:
            valore = float(valore)
            validi = self._model.costruisci_grafo(valore)
            nodi = self._model.get_num_nodes()
            collegamenti = self._model.get_num_edges()
            n=1
            self._view.lista_visualizzazione.controls.clear()
            self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di filiali: {nodi}"))
            self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero collegamenti: {collegamenti}"))
            for origine, destinazione, dati in validi.edges(data=True):
                nome_origine = self._model._filiali[origine].nome
                provincia_origine = self._model._filiali[origine].provincia
                nome_destinazione = self._model._filiali[destinazione].nome
                provincia_destinazione = self._model._filiali[destinazione].provincia
                self._view.lista_visualizzazione.controls.append(ft.Text(f"{n}) [ {nome_origine} ({provincia_origine}) --> {nome_destinazione} ({provincia_destinazione}) ] -- Importo medio per bonifico: {dati['weight']:.2f}€"))
                n+=1

            self._view.page.update()

        except ValueError:
            self._alert.show_alert("❌ Inserire un valore numerico valido!")

