import streamlit as st

st.set_page_config(page_title="CV - Ousmane Traoré", layout="wide")

# ----- SIDEBAR -----
with st.sidebar:
    
    st.title("Lassana Ousmane Traoré")
    st.write("📍Dakar, senegal")
    st.write("📧 tlassanaousmane@gmail.com")
    st.write("📞 +221 773891009")
    st.header("🌍 Langues")
    st.write("•	Français : Courant")
    st.write("•	Anglais : basique")
    
    st.header("🚀 Projets")
    st.write("📊 Application de convertisseur m-km avec python")
    st.link_button("🔗 Voir l'application", "https://appousmanetraore-dljjsr7u5tqz7cmahcl8xk.streamlit.app/")
# ----- MAIN -----
st.markdown("""
    <style>
    .main {
        background: linear-gradient(to right, #1e3c72, #2a5298);
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Tehnicien superieur en geomatique")

st.write("""
Étudiant en 2ᵉ année de BTS Géomatique, passionné par les technologies géospatiales et le développement d’applications avec Python. Entrepreneur et porteur du projet SkyView EPT, une solution innovante dédiée aux professionnels de l’immobilier pour la valorisation détaillée des biens. Rigoureux, autonome et orienté solution.
""")

st.markdown("---")

st.header("Expérience professionnelle")
st.header("Fondateur & Développeur-Skyview ept")
st.write("""
                2024 – Présent
		Conception et développement d’une application dédiée aux professionnels de l’immobilier
		Intégration de données géospatiales et cartographiques
		Développement des fonctionnalités en Python
		Structuration des informations détaillées des biens (localisation, environnement, données techniques)
		Étude de marché et stratégie entrepreneurial""")

st.markdown("---")
st.header("        formation")
st.header("BTS Géomatique-CEDT G 15")
st.write("2024 – 2026 (en cours)")
st.write("•	Systèmes d’Information Géographique (SIG)")
st.write("•	Cartographie numérique")
st.write("•	Traitement et analyse de données spatiales")
st.write("•	Télédétection")

st.markdown("---")    
st.header("        🛠 Compétences")
st.header("""SIG, CARTOGRAPHIE, PHOTOGRAMETRIE, TELEDETECTION, TOPOGRAPHIE, DEVLOPPEUR""")

col1, col2 = st.columns(2)

with col1:
    st.subheader("LOGICIELS")
    st.write("- QGIS/AUTOCAD")
    st.write("- ARCGIS/GOOGLE EARTH")
    st.write("- ERDAS/METASHAPE/")

with col2:
    st.subheader("Module")
    st.write("- Base de donné sql et spatiale")
    st.write("- Georeferencement/jointure")
    st.write("- Création de model 3D/MNT/MNS")

st.markdown("---")
st.header("🚀 Compétences entrepreneuriales")
st.write("•Gestion de projet")
st.write("•Analyse de besoins clients")
st.write("•Innovation et conception de solutions")
st.write("•Communication professionnelle")
          
st.markdown("---")

st.header("""🎯 Centres d’intérêt""")
st.write("""•Technologies géospatiales""")
st.write("•	Innovation numérique")
st.write("•	Entrepreneuriat")
st.markdown("---")
st.success("Merci pour le temps de lecture🙌")



