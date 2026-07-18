from etudiant import GestionEtudiants

def afficher_menu():
    print("\n==============================")
    print("     GESTION DES ETUDIANTS    ")
    print("==============================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Modifier un étudiant")
    print("5. Supprimer un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")

def main():
    gestion = GestionEtudiants()
    
    while True:
        afficher_menu()
        choix = input("Votre choix : ")
        
        if choix == '1':
            print("\n--- Ajout d'un étudiant ---")
            matricule = input("Matricule : ")
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            try:
                age = int(input("Âge : "))
                classe = input("Classe : ")
                moyenne = float(input("Moyenne : "))
                gestion.ajouter_etudiant(matricule, nom, prenom, age, classe, moyenne)
            except ValueError:
                print("Erreur : L'âge doit être un nombre entier et la moyenne un nombre.")
                
        elif choix == '2':
            print("\n--- Liste des étudiants ---")
            gestion.afficher_etudiants()
            
        elif choix == '3':
            print("\n--- Recherche d'un étudiant ---")
            matricule = input("Entrez le matricule de l'étudiant à rechercher : ")
            gestion.rechercher_etudiant(matricule)
            
        elif choix == '4':
            print("\n--- Modification d'un étudiant ---")
            matricule = input("Entrez le matricule de l'étudiant à modifier : ")
            print("Laissez le champ vide et appuyez sur Entrée si vous ne souhaitez pas le modifier.")
            nouvelles_infos = {}
            
            nom = input("Nouveau Nom : ")
            if nom: nouvelles_infos["Nom"] = nom
            
            prenom = input("Nouveau Prénom : ")
            if prenom: nouvelles_infos["Prénom"] = prenom
            
            age_str = input("Nouvel Âge : ")
            if age_str:
                try:
                    nouvelles_infos["Âge"] = int(age_str)
                except ValueError:
                    print("Erreur : L'âge doit être un nombre.")
            
            classe = input("Nouvelle Classe : ")
            if classe: nouvelles_infos["Classe"] = classe
            
            moyenne_str = input("Nouvelle Moyenne : ")
            if moyenne_str:
                try:
                    nouvelles_infos["Moyenne"] = float(moyenne_str)
                except ValueError:
                    print("Erreur : La moyenne doit être un nombre.")
                    
            if nouvelles_infos:
                gestion.modifier_etudiant(matricule, nouvelles_infos)
            else:
                print("Aucune modification apportée.")
                
        elif choix == '5':
            print("\n--- Suppression d'un étudiant ---")
            matricule = input("Entrez le matricule de l'étudiant à supprimer : ")
            gestion.supprimer_etudiant(matricule)
            
        elif choix == '6':
            gestion.afficher_statistiques()
            
        elif choix == '7':
            print("\nFermeture de l'application. Au revoir !")
            break
            
        else:
            print("\nChoix invalide. Veuillez sélectionner une option entre 1 et 7.")

if __name__ == "__main__":
    main()
