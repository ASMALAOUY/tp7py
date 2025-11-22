from datetime import datetime
import json
from abc import ABC, abstractmethod

class Horodatable:
    def horodatage(self):
        print(f"[LOG] Action à {datetime.now()}")


class Validable(ABC):
    @abstractmethod
    def valider(self):
        pass


class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False, indent=4, default=str)


class Historisable:
    def __init__(self, *args, **kwargs):
        self._historique = []
        super().__init__(*args, **kwargs)

    def enregistrer_action(self, action):
        self._historique.append((datetime.now(), action))

    def afficher_historique(self):
        for date, action in self._historique:
            print(f"{date} : {action}")


class Document(Horodatable, Serializable, Historisable, Validable):
    def __init__(self, titre, contenu):
        super().__init__()
        self.titre = titre
        self.contenu = contenu

    def valider(self):
        if not self.titre:
            raise ValueError("Titre manquant")
        print("Validation OK")

    def sauvegarder(self):
        self.horodatage()
        self.valider()
        self.enregistrer_action("Sauvegarde du document")
        print(f"Document '{self.titre}' sauvegardé.")



doc = Document("Rapport", "Contenu important")
doc.sauvegarder()

print("\nJSON :")
print(doc.to_json())

print("\nHistorique :")
doc.afficher_historique()
