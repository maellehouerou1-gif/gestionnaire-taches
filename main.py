import json
from pathlib import Path

FICHIER_TACHES = Path("taches.json")


def charger_taches():
    """Charge les tâches depuis le fichier JSON."""
    if not FICHIER_TACHES.exists():
        return []
    try:
        with FICHIER_TACHES.open("r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except (json.JSONDecodeError, OSError):
        print("Attention : impossible de lire taches.json. Une liste vide sera utilisée.")
        return []


def sauvegarder_taches(taches):
    """Enregistre les tâches dans le fichier JSON."""
    with FICHIER_TACHES.open("w", encoding="utf-8") as fichier:
        json.dump(taches, fichier, ensure_ascii=False, indent=4)


def afficher_taches(taches):
    """Affiche toutes les tâches."""
    if not taches:
        print("\nAucune tâche pour le moment.")
        return

    print("\n--- LISTE DES TÂCHES ---")
    for numero, tache in enumerate(taches, start=1):
        statut = "Terminée" if tache["terminee"] else "À faire"
        print(f'{numero}. [{statut}] {tache["titre"]}')


def ajouter_tache(taches):
    titre = input("Description de la tâche : ").strip()
    if not titre:
        print("La description ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    sauvegarder_taches(taches)
    print("Tâche ajoutée avec succès.")


def terminer_tache(taches):
    afficher_taches(taches)
    if not taches:
        return
    try:
        numero = int(input("Numéro de la tâche terminée : "))
        if 1 <= numero <= len(taches):
            taches[numero - 1]["terminee"] = True
            sauvegarder_taches(taches)
            print("Tâche marquée comme terminée.")
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Veuillez saisir un nombre.")


def supprimer_tache(taches):
    afficher_taches(taches)
    if not taches:
        return
    try:
        numero = int(input("Numéro de la tâche à supprimer : "))
        if 1 <= numero <= len(taches):
            tache = taches.pop(numero - 1)
            sauvegarder_taches(taches)
            print(f'Tâche « {tache["titre"]} » supprimée.')
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Veuillez saisir un nombre.")


def menu():
    taches = charger_taches()

    while True:
        print("\n====== GESTIONNAIRE DE TÂCHES ======")
        print("1. Afficher les tâches")
        print("2. Ajouter une tâche")
        print("3. Marquer une tâche comme terminée")
        print("4. Supprimer une tâche")
        print("5. Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_taches(taches)
        elif choix == "2":
            ajouter_tache(taches)
        elif choix == "3":
            terminer_tache(taches)
        elif choix == "4":
            supprimer_tache(taches)
        elif choix == "5":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Sélectionnez un nombre de 1 à 5.")


if __name__ == "__main__":
    menu()
