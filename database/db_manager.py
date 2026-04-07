import sqlite3
import os

def connecter_db():
    """Crée une connexion à la base de données SQLite."""
    # On s'assure que le chemin vers le dossier database est correct
    db_path = os.path.join(os.path.dirname(__file__), 'village.db')
    return sqlite3.connect(db_path)

def initialiser_table():
    """Crée la table des membres si elle n'existe pas encore."""
    conn = connecter_db()
    cursor = conn.cursor()
    
    # Correction : Utilisation de NOT NULL (syntaxe SQL)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS membres (
            id_unique TEXT PRIMARY KEY,
            nom TEXT NOT NULL,               
            prenom TEXT NOT NULL,            
            annee_naissance INTEGER,         
            famille TEXT,                    
            telephone TEXT,                  
            localisation TEXT,               
            est_vivant BOOLEAN DEFAULT 1,    
            date_deces TEXT DEFAULT NULL     
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Base de données initialisée avec succès.")

if __name__ == "__main__":
    # Test rapide pour vérifier que le fichier fonctionne
    initialiser_table()