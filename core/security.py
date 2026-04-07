class VillageSecurity:
    @staticmethod
    def masquer_telephone(numero, est_admin=False):
        """
        Masque le numéro de téléphone pour protéger la vie privée.
        Seul l'admin (le Chef) peut voir le numéro complet.
        """
        if not numero or str(numero).strip() == "":
            return "Non renseigné"
            
        if est_admin:
            # Le Chef ou le Scribe autorisé voit le numéro en entier
            return numero  
            
        # Pour les autres, on affiche seulement le début et la fin
        # Exemple : 07 ** ** 89
        num_str = str(numero).strip()
        if len(num_str) >= 8:
            return f"{num_str[:2]} ** ** {num_str[-2:]}"
        else:
            return "** ** ** **"

if __name__ == "__main__":
    # Petit test pour vérifier la protection
    sec = VillageSecurity()
    test_num = "0708091011"
    print(f"--- TEST DE SÉCURITÉ ---")
    print(f"Vue Villageois (Protégée) : {sec.masquer_telephone(test_num, est_admin=False)}")
    print(f"Vue Chef (Complète) : {sec.masquer_telephone(test_num, est_admin=True)}")