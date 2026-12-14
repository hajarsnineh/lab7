import json
from datetime import datetime


# Mixin pour la sérialisation JSON
class Serializable:

    def to_json(self):
        return json.dumps(self.__dict__, default=str)

    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))


# Mixin pour conserver l'historique
class Historisable:

    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        self.historique.append(
            (datetime.now(), self.__dict__.copy())
        )


# Mixin pour journaliser les actions
class Journalisable:

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")