from contrat import Contrat

# Création d'un contrat
c = Contrat(1, "Initial")

# Modification du contrat
c.modifier("Révisé")

# Affichage JSON
print(c.to_json())