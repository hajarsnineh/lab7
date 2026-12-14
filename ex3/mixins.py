from datetime import datetime


# Mixin de validation
class ValidationMixin:

    def valider(self):
        if not self.titre or not self.titre.strip():
            raise ValueError("Le titre est obligatoire !")


# Mixin de gestion de l'historique
class HistoriqueMixin:

    def __init__(self):
        self.historique = []

    def enregistrer_historique(self):
        self.historique.append(self.description)


# Mixin de journalisation
class JournalisationMixin:

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()} : {message}")