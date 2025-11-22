import json
from datetime import datetime

class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False, default=str)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))

class Historisable:
    def __init__(self, *args, **kwargs):
        self.historique = []
        super().__init__(*args, **kwargs)

    def enregistrer_etat(self):
        snapshot = {
            "timestamp": datetime.now(),
            "etat": {k: v for k, v in self.__dict__.items() if k != "historique"}
        }
        self.historique.append(snapshot)

class Journalisable:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")

class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id, description):
        super().__init__()
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc

c = Contrat(1, "Initial")
c.modifier("Révisé")
print(c.to_json())
