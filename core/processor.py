from datetime import datetime

class VillageLogic:
    @staticmethod
    def calculer_tranche(annee_naissance):
        """Détermine la catégorie sociale selon les 4 tranches définies."""
        try:
            annee_actuelle = datetime.now().year
            age = annee_actuelle - int(annee_naissance)
            
            if age <= 18:
                return "0-18 (Enfance/Scolarité)"
            elif 19 <= age <= 30:
                return "19-30 (Force Vive)"
            elif 31 <= age <= 50:
                return "31-50 (Piliers/Cadres)"
            else:
                return "50+ (Sagesse/Doyens)"
        except ValueError:
            return "Année invalide"

    @staticmethod
    def generer_id(nom, prenom, annee):
        """Crée un identifiant unique pour éviter les doublons."""
        # On nettoie les espaces et on met tout en minuscule
        n = nom.strip().lower().replace(" ", "")
        p = prenom.strip().lower().replace(" ", "")
        return f"{n}_{p}_{annee}"

if __name__ == "__main__":
    # Petit test de vérification
    logic = VillageLogic()
    print(f"Test Tranche (1995) : {logic.calculer_tranche(1995)}")
    print(f"Test ID (Keita, Moussa, 1995) : {logic.generer_id('Keita', 'Moussa', 1995)}")