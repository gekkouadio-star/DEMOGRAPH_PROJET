import streamlit as st
import pandas as pd
import os
import shutil
from datetime import datetime
import plotly.express as px  # Ajout pour les graphiques colorés
from streamlit_option_menu import option_menu 
from database.db_manager import connecter_db, initialiser_table
from core.processor import VillageLogic
from core.security import VillageSecurity

# --- SÉCURITÉ DÉPLOIEMENT CLOUD : CRÉATION DU DOSSIER BASE DE DONNÉES ---
if not os.path.exists("database"):
    os.makedirs("database")

# --- 1. CONFIGURATION ET STYLE ---
st.set_page_config(page_title="SYSTÈME RDMV PRO", layout="wide")
initialiser_table()

# --- FONCTION DE MIGRATION (Pour ajouter les nouvelles colonnes sans erreur) ---
def migrer_base_de_donnees():
    conn = connecter_db()
    cursor = conn.cursor()
    # Ajout de valeurs par défaut pour éviter les erreurs 'nan' sur les anciens membres
    nouvelles_colonnes = [
        ("sexe", "TEXT DEFAULT 'M'"),
        ("nom_pere", "TEXT DEFAULT 'INCONNU'"),
        ("nom_mere", "TEXT DEFAULT 'INCONNUE'"),
        ("jour_naissance", "INTEGER DEFAULT 1"),
        ("mois_naissance", "INTEGER DEFAULT 1")
    ]
    for col, type_col in nouvelles_colonnes:
        try:
            cursor.execute(f"ALTER TABLE membres ADD COLUMN {col} {type_col}")
        except:
            pass # La colonne existe déjà
    conn.commit()
    conn.close()

migrer_base_de_donnees()

# Système de session pour l'authentification
if 'authentifie' not in st.session_state:
    st.session_state['authentifie'] = False

# Injection CSS pour des couleurs attirantes et un look "Admin Pro"
st.markdown("""
    <style>
    /* En-tête avec dégradé subtil */
    .main-header {
        border-left: 10px solid #0D6EFD;
        padding: 25px;
        border-radius: 15px;
        background: linear-gradient(90deg, #F8F9FA 0%, #E9ECEF 100%);
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.05);
    }
    .main-header h1 {
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 900;
        color: #1E1E1E;
        margin: 0;
    }
    
    /* Cartes de statistiques colorées */
    [data-testid="stMetricValue"] {
        color: #0D6EFD;
        font-family: 'Monaco', monospace;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
        border: 1px solid #dee2e6;
    }

    /* Boutons stylisés */
    div.stButton > button {
        text-transform: uppercase;
        font-weight: bold;
        border-radius: 8px;
        background-color: #0D6EFD;
        color: white;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #0056b3;
        border-color: #0056b3;
    }

    h2, h3 { 
        text-transform: uppercase; 
        color: #343a40;
        border-bottom: 3px solid #0D6EFD; 
        padding-bottom: 8px; 
        margin-top: 25px;
    }

    /* Style Signature Développeur */
    .dev-credits {
        margin-top: 40px;
        padding: 15px;
        border-top: 1px solid #eee;
        text-align: center;
    }
    .dev-credits p {
        font-size: 11px;
        color: #7f8c8d;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        line-height: 1.6;
    }
    .dev-name {
        color: #2c3e50;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# --- FONCTION DE LOGIN ---
def ecran_connexion():
    st.markdown("<br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.markdown('<div class="main-header"><h1>ACCÈS RÉSERVÉ</h1><p>GÉRARD - ADMINISTRATEUR</p></div>', unsafe_allow_html=True)
        mdp = st.text_input("ENTREZ LE CODE D'ACCÈS", type="password")
        if st.button("DÉVERROUILLER LE SYSTÈME"):
            if mdp == "2026": 
                st.session_state['authentifie'] = True
                st.rerun()
            else:
                st.error("CODE INCORRECT")

# Vérification de l'accès
if not st.session_state['authentifie']:
    ecran_connexion()
else:
    # --- 2. EN-TÊTE ---
    st.markdown("""
        <div class="main-header">
            <h1>🏛️ Répertoire Démographique & Mémoriel</h1>
            <p style="color: #6c757d; font-weight: bold; margin-top:5px;">GOUVERNANCE LOCALE • PROTECTION DES DONNÉES • MÉMOIRE DES ANCÊTRES</p>
        </div>
        """, unsafe_allow_html=True)

    # --- 3. NAVIGATION (OPTION MENU) ---
    with st.sidebar:
        st.markdown("""
            <div style="text-align: center; margin-top: -10px; margin-bottom: 20px;">
                <h3 style="font-weight: bold; font-size: 16px; color: #31333F; border-bottom: none;">
                    ESPACE ADMINISTRATEUR
                </h3>
            </div>
        """, unsafe_allow_html=True)
        
        choix = option_menu(
            menu_title="MENU PRINCIPAL",
            options=[
                "ACCUEIL & STATISTIQUE", 
                "NOUVEL ENREGISTREMENT", 
                "RECHERCHE & MODIFICATION", 
                "REGISTRE DE LA MÉMOIRE", 
                "EXPORT & ADMINISTRATION"
            ],
            icons=["speedometer2", "person-plus", "search", "heart", "cloud-download"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"padding": "5!important", "background-color": "#fafafa"},
                "icon": {"color": "#0D6EFD", "font-size": "18px"}, 
                "nav-link": {"font-size": "13px", "text-align": "left", "margin":"0px", "--hover-color": "#eee", "font-weight": "600", "text-transform": "uppercase"},
                "nav-link-selected": {"background-color": "#0D6EFD"},
            }
        )

        if st.button("🚪 DÉCONNEXION"):
            st.session_state['authentifie'] = False
            st.rerun()

        st.markdown("""
            <div class="dev-credits">
                <p>Développé par <span class="dev-name">Gérard</span></p>
                <p>Destiné au dénombrement de la population</p>
                <p style="font-size: 9px; margin-top: 10px;">© 2026 • Projet Souveraineté Digitale</p>
            </div>
        """, unsafe_allow_html=True)

    # --- 4. LOGIQUE DES SECTIONS ---
    conn = connecter_db()

    # --- SECTION : ACCUEIL ---
    if choix == "ACCUEIL & STATISTIQUE":
        st.subheader("État Civil du Village")
        df = pd.read_sql_query("SELECT * FROM membres WHERE est_vivant = 1", conn)
        
        if not df.empty:
            # Correction des données manquantes pour les anciens membres
            df['sexe'] = df['sexe'].fillna('M')
            df['Tranche'] = df['annee_naissance'].apply(VillageLogic.calculer_tranche)
            
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("TOTAL VIVANTS", len(df))
            m2.metric("HOMMES", len(df[df['sexe'] == "M"]))
            m3.metric("FEMMES", len(df[df['sexe'] == "F"]))
            m4.metric("DOYEN", f"{datetime.now().year - df['annee_naissance'].min()} ANS")
            
            st.markdown("### RÉPARTITION PAR TRANCHE D'ÂGE ET PAR SEXE")
            
            # Préparation des données groupées par Tranche et Sexe
            stats_sexe_age = df.groupby(['Tranche', 'sexe']).size().reset_index(name='Nombre')
            
            # Création du graphique avec deux couleurs (M et F)
            fig = px.bar(
                stats_sexe_age, 
                x='Tranche', 
                y='Nombre', 
                color='sexe',
                barmode='group', 
                color_discrete_map={'M': '#0D6EFD', 'F': '#FF69B4'}, # Bleu et Rose
                text='Nombre',
                category_orders={"Tranche": ["0-18 (Enfance/Scolarité)", "19-30 (Force Vive)", "31-50 (Piliers/Cadres)", "50+ (Sagesse/Doyens)"]}
            )
            
            # Calcul du total par tranche pour l'affichage au sommet de la branche
            totals = df.groupby('Tranche').size().reset_index(name='Total')
            for i, row in totals.iterrows():
                fig.add_annotation(
                    x=row['Tranche'],
                    y=row['Total'],
                    text=f"Total: {row['Total']}",
                    showarrow=False,
                    yshift=12,
                    font=dict(color="#333", size=12, weight="bold")
                )

            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                xaxis_title="",
                yaxis_title="Effectif",
                legend_title="Sexe"
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("AUCUNE DONNÉE DISPONIBLE.")

    # --- SECTION : ENREGISTREMENT ---
    elif choix == "NOUVEL ENREGISTREMENT":
        st.subheader("INSCRIPTION OFFICIELLE")
        with st.form("form_ajout", clear_on_submit=True):
            c1, c2 = st.columns(2)
            with c1:
                nom = st.text_input("NOM DE FAMILLE").upper()
                prenom = st.text_input("PRÉNOM(S)").upper()
                
                # --- AJOUT JOUR, MOIS, ANNÉE ---
                col_j, col_m, col_a = st.columns(3)
                jour = col_j.number_input("JOUR", 1, 31, 1)
                mois = col_m.number_input("MOIS", 1, 12, 1)
                annee = col_a.number_input("ANNÉE", 1900, 2026, 2000)
                
                sexe = st.radio("SEXE", ["M", "F"], horizontal=True)
            with c2:
                pere = st.text_input("NOM & PRÉNOMS DU PÈRE").upper()
                mere = st.text_input("NOM & PRÉNOMS DE LA MÈRE").upper()
                tel = st.text_input("NUMÉRO DE CONTACT")
                lieu = st.selectbox("LIEU DE RÉSIDENCE ACTUEL", ["AU VILLAGE", "EN VILLE", "À L'ÉTRANGER"])
            
            if st.form_submit_button("VALIDER L'ENREGISTREMENT"):
                # Génération d'ID incluant jour et mois pour éviter les doublons
                id_u = f"{nom[:3]}{prenom[:2]}{jour}{mois}{annee}"
                try:
                    conn.execute("""INSERT INTO membres 
                        (id_unique, nom, prenom, jour_naissance, mois_naissance, annee_naissance, sexe, nom_pere, nom_mere, telephone, localisation) 
                        VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                        (id_u, nom, prenom, jour, mois, annee, sexe, pere, mere, tel, lieu))
                    conn.commit()
                    st.success(f"✅ SUCCÈS : {id_u} AJOUTÉ.")
                except:
                    st.error("⚠️ ERREUR : DÉJÀ ENREGISTRÉ.")

    # --- SECTION : RECHERCHE & MODIFICATION ---
    elif choix == "RECHERCHE & MODIFICATION":
        st.subheader("RECHERCHE ET GESTION")
        df_search = pd.read_sql_query("SELECT * FROM membres WHERE est_vivant = 1", conn)
        
        if not df_search.empty:
            # Sécurité pour le texte de sélection
            df_search['nom'] = df_search['nom'].fillna('')
            df_search['prenom'] = df_search['prenom'].fillna('')
            df_search['sexe'] = df_search['sexe'].fillna('M')
            # Modification du label pour afficher la date complète
            df_search['label'] = df_search['nom'] + " " + df_search['prenom'] + " (" + df_search['jour_naissance'].astype(str) + "/" + df_search['mois_naissance'].astype(str) + "/" + df_search['annee_naissance'].astype(str) + ")"
            
            selection = st.selectbox("RECHERCHER UN MEMBRE", options=["--- SÉLECTIONNER ---"] + list(df_search['label'].values))
            
            if selection != "--- SÉLECTIONNER ---":
                row = df_search[df_search['label'] == selection].iloc[0]
                st.markdown(f"### 👤 {row['nom']} {row['prenom']}")
                col_a, col_b = st.columns(2)
                with col_a:
                    st.info(f"ID : {row['id_unique']}")
                    st.info(f"NÉ LE : {row['jour_naissance']}/{row['mois_naissance']}/{row['annee_naissance']}")
                    st.info(f"PÈRE : {row['nom_pere']}")
                    st.info(f"MÈRE : {row['nom_mere']}")
                with col_b:
                    st.info(f"LOCALISATION : {row['localisation']}")
                    st.info(f"TÉLÉPHONE : {row['telephone']}")
                    if st.button("🚨 DÉCLARER DÉCÉDÉ"):
                        date_d = datetime.now().strftime("%d/%m/%Y")
                        conn.execute("UPDATE membres SET est_vivant = 0, date_deces = ? WHERE id_unique = ?", (date_d, row['id_unique']))
                        conn.commit()
                        st.success("REGISTRE MIS À JOUR")
                        st.rerun()
        else:
            st.warning("BASE VIDE.")

    # --- SECTION : MÉMOIRE (Version Déroulante / Expander) ---
    elif choix == "REGISTRE DE LA MÉMOIRE":
        st.subheader("📖 HONNEUR AUX ANCÊTRES")
        # Sélection incluant les nouvelles colonnes
        df_m = pd.read_sql_query("SELECT nom, prenom, nom_pere, nom_mere, jour_naissance, mois_naissance, annee_naissance, date_deces FROM membres WHERE est_vivant = 0", conn)
        
        if not df_m.empty:
            st.write(f"Le village honore la mémoire de **{len(df_m)}** ancêtres.")
            # On boucle sur chaque ligne pour créer un expander par personne
            for index, row in df_m.iterrows():
                # Création d'un volet déroulant pour chaque ancêtre
                with st.expander(f"🕊️ {row['nom']} {row['prenom']} (Né(e) le {row['jour_naissance']}/{row['mois_naissance']}/{row['annee_naissance']})"):
                    c1, c2 = st.columns(2)
                    with c1:
                        st.write(f"**Date du décès :** {row['date_deces']}")
                        st.write(f"**Né(e) le :** {row['jour_naissance']}/{row['mois_naissance']}/{row['annee_naissance']}")
                    with c2:
                        st.write(f"**Fils/Fille de :** {row['nom_pere']}")
                        st.write(f"**Et de :** {row['nom_mere']}")
                    st.markdown("---")
        else:
            st.info("LE REGISTRE EST ACTUELLEMENT VIDE. AUCUN DÉCÈS N'A ÉTÉ ENREGISTRÉ.")

    # --- SECTION : EXPORT ---
    elif choix == "EXPORT & ADMINISTRATION":
        st.subheader("📥 EXTRACTION ET SÉCURITÉ")
        col_ex, col_bk = st.columns(2)
        
        with col_ex:
            st.write("Générer le rapport Excel")
            if st.button("📥 GÉNÉRER EXCEL"):
                path = "exports/Rapport_Village.xlsx"
                if not os.path.exists("exports"): os.makedirs("exports")
                pd.read_sql_query("SELECT * FROM membres", conn).to_excel(path, index=False)
                st.success(f"EXPORTÉ : {path}")

        with col_bk:
            st.write("Sauvegarder la base de données")
            if st.button("🛡️ LANCER BACKUP SYSTÈME"):
                if not os.path.exists("backups"): os.makedirs("backups")
                date_bk = datetime.now().strftime("%Y%m%d_%H%M")
                shutil.copy2("database/village.db", f"backups/village_backup_{date_bk}.db")
                st.success(f"SAUVEGARDE RÉUSSIE DANS /backups/")

    conn.close()