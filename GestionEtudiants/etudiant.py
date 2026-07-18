# etudiant.py

class GestionEtudiants:
    def __init__(self):
        # La liste contient les étudiants représentés sous forme de dictionnaires
        self.etudiants = []

    def creer_etudiant_dict(self, matricule, nom, prenom, age, classe, moyenne):
        """Crée et retourne un dictionnaire représentant un étudiant."""
        return {
            "Matricule": matricule,
            "Nom": nom,
            "Prénom": prenom,
            "Âge": age,
            "Classe": classe,
            "Moyenne": moyenne
        }

    def ajouter_etudiant(self, matricule, nom, prenom, age, classe, moyenne):
        """Ajoute un nouvel étudiant à la liste."""
        # Vérifier si le matricule existe déjà
        for et in self.etudiants:
            if et["Matricule"] == matricule:
                print(f"Erreur : L'étudiant avec le matricule {matricule} existe déjà.")
                return False
        
        nouvel_etudiant = self.creer_etudiant_dict(matricule, nom, prenom, age, classe, moyenne)
        self.etudiants.append(nouvel_etudiant)
        print(f"Étudiant {nom} {prenom} ajouté avec succès.")
        return True

    def afficher_etudiants(self):
        """Affiche tous les étudiants."""
        if not self.etudiants:
            print("Aucun étudiant enregistré.")
            return
        
        print(f"\n{'Matricule':<10} | {'Nom':<15} | {'Prénom':<15} | {'Âge':<5} | {'Classe':<10} | {'Moyenne':<8}")
        print("-" * 75)
        for et in self.etudiants:
            print(f"{et['Matricule']:<10} | {et['Nom']:<15} | {et['Prénom']:<15} | {et['Âge']:<5} | {et['Classe']:<10} | {et['Moyenne']:<8}")
        print("\n")

    def rechercher_etudiant(self, matricule):
        """Recherche et affiche les informations d'un étudiant à partir de son matricule."""
        for et in self.etudiants:
            if et["Matricule"] == matricule:
                print(f"\n--- Informations de l'étudiant {matricule} ---")
                print(f"Nom       : {et['Nom']}")
                print(f"Prénom    : {et['Prénom']}")
                print(f"Âge       : {et['Âge']}")
                print(f"Classe    : {et['Classe']}")
                print(f"Moyenne   : {et['Moyenne']}")
                print("-" * (34 + len(matricule)))
                return et
        
        print(f"Erreur : Aucun étudiant trouvé avec le matricule {matricule}.")
        return None

    def modifier_etudiant(self, matricule, nouvelles_infos):
        """Modifie les informations d'un étudiant existant (identifié par son matricule)."""
        for et in self.etudiants:
            if et["Matricule"] == matricule:
                et.update(nouvelles_infos)
                print(f"Étudiant {matricule} modifié avec succès.")
                return True
                
        print(f"Erreur : Étudiant avec le matricule {matricule} introuvable.")
        return False

    def supprimer_etudiant(self, matricule):
        """Supprime un étudiant de la liste en fonction de son matricule."""
        for i, et in enumerate(self.etudiants):
            if et["Matricule"] == matricule:
                del self.etudiants[i]
                print(f"Étudiant {matricule} supprimé avec succès.")
                return True
                
        print(f"Erreur : Étudiant avec le matricule {matricule} introuvable.")
        return False

    def afficher_statistiques(self):
        """Affiche le nombre d'étudiants, la moyenne générale, max et min."""
        total = len(self.etudiants)
        if total == 0:
            print("\nAucun étudiant enregistré pour calculer les statistiques.")
            return

        moyennes = [et["Moyenne"] for et in self.etudiants]
        moyenne_generale = sum(moyennes) / total
        meilleure_moyenne = max(moyennes)
        faible_moyenne = min(moyennes)

        print("\n--- Statistiques ---")
        print(f"Nombre total d'étudiants : {total}")
        print(f"Moyenne générale         : {moyenne_generale:.2f}")
        print(f"Meilleure moyenne        : {meilleure_moyenne:.2f}")
        print(f"Plus faible moyenne      : {faible_moyenne:.2f}")
        print("--------------------")
