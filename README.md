# 🏛️ SYSTÈME RDMV PRO
> **Répertoire Démographique & Mémoriel du Village**

RDMV PRO est une solution de gestion civile moderne et sécurisée, conçue pour assurer le dénombrement précis de la population et honorer la mémoire des ancêtres. Développé par **Gérard**, ce projet s'inscrit dans une démarche de **Souveraineté Digitale**.

---

## 🌟 Points Forts
* **Interface Admin Pro** : Un design épuré avec un menu de navigation intuitif.
* **Statistiques Dynamiques** : Analyse automatique de la pyramide des âges et de la répartition par sexe.
* **Registre de la Mémoire** : Un espace sacré utilisant des menus déroulants pour une consultation élégante des défunts.
* **Sécurité & Backups** : Système de verrouillage par code et outils de sauvegarde de la base de données intégrés.

---

## Fonctionnalités Clés

### Tableaux de Bord
Affichage en temps réel du nombre de vivants, des effectifs par sexe et identification du doyen du village. Utilisation de graphiques **Plotly** pour une visualisation professionnelle.

### Gestion des Entrées
Enregistrement rigoureux des membres incluant :
* Identité complète et Année de naissance.
* Filiation détaillée (Noms du père et de la mère).
* Localisation géographique (Village, Ville, Diaspora).
* Génération automatique d'un **ID Unique**.

### Recherche et Mutation
Moteur de recherche intégré pour retrouver un membre et bouton d'urgence pour **déclarer un décès**, ce qui transfère automatiquement le profil vers le Registre de la Mémoire.

### 🕊️ Registre de la Mémoire
Affichage respectueux des ancêtres sous forme d'**accordéons (expanders)**, permettant de consulter les détails de leur vie et de leur lignée sans encombrer l'écran.

### 🛡️ Administration
* **Export Excel** : Génération de rapports complets en un clic.
* **Sauvegarde (Backup)** : Clonage de la base de données SQLite pour prévenir toute perte de données.

---

## Installation rapide

1. **Cloner le projet** et installer les dépendances :
   ```bash
   pip install streamlit pandas plotly streamlit-option_menu openpyxl