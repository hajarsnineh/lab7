from tache import Tache

# Création d'une tâche
tache = Tache("Projet Python", "Début du projet")

# Première modification
tache.mettre_a_jour("Développement en cours")

# Deuxième modification
tache.mettre_a_jour("Projet terminé")

# Afficher l'historique
tache.afficher_historique()

# Afficher les informations actuelles
print("\n--- Informations de la tâche ---")
print("Titre :", tache.titre)
print("Description :", tache.description)
print("Date de création :", tache.date_creation)

# Tester la validation
print("\n--- Test de validation ---")

try:
    tache_invalide = Tache("   ", "Description test")
except ValueError as e:
    print("Erreur :", e)