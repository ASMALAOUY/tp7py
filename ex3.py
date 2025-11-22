from datetime import datetime
import copy

class ValidationMixin:
    def _valider_titre(self, titre):
        if not titre or not titre.strip():
            raise ValueError("Le titre doit être renseigné et non vide.")

class HistoriqueMixin:
    def __init__(self):
        self._historique = []

    def _enregistrer_historique(self, description):
        self._historique.append(copy.deepcopy(description))

    def afficher_historique(self):
        return self._historique.copy()

class JournalisationMixin:
    def _journaliser(self, action):
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {action}")

class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        HistoriqueMixin.__init__(self)
        self._valider_titre(titre)
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self._journaliser(f"Tâche créée : '{self.titre}'")

    def mettre_a_jour(self, nouvelle_description):
        self._enregistrer_historique(self.description)
        self.description = nouvelle_description
        self._journaliser(f"Tâche mise à jour : '{self.titre}'")

if __name__ == "__main__":
    t = Tache("Rédiger rapport", "Rédiger le rapport annuel")
    t.mettre_a_jour("Rédiger et relire le rapport annuel")
    t.mettre_a_jour("Envoyer le rapport annuel par email")
    for i, desc in enumerate(t.afficher_historique(), start=1):
        print(f"{i}: {desc}")
