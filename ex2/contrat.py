from mixins import Serializable, Historisable, Journalisable


class Contrat(Serializable, Historisable, Journalisable):

    def __init__(self, id, description):
        Historisable.__init__(self)

        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")

        self.enregistrer_etat()

        self.description = nouvelle_desc