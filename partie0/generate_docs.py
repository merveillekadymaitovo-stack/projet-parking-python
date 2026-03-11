"""
Script de génération automatique de documentation DreamPark
===========================================================

Ce script :
 - génère la documentation HTML de tous les modules Python (via pydoc)
 - déplace les fichiers générés dans /docs/
 - crée un index HTML stylisé dans /docs/index.html
 - organise les modules par dossier (Model, Controllers, Tests, etc.)
 - permet de naviguer dans toutes les pages via une interface moderne

Utilisation :
----------------
> python generate_docs.py

Les fichiers seront ouverts avec votre navigateur depuis :
    docs/index.html
"""

import os
import subprocess
from pathlib import Path
from datetime import datetime
import webbrowser

# --- Configuration ---
RACINE = Path(__file__).parent
DOSSIER_DOCS = RACINE / "docs"
DOSSIER_DOCS.mkdir(exist_ok=True)

# --- Récupération de tous les fichiers Python ---
modules = []
exclusions = ["generate_docs.py", "__pycache__"]

for chemin, dossiers, fichiers in os.walk(RACINE):
    # Exclure certains dossiers
    dossiers[:] = [d for d in dossiers if d not in exclusions]
    
    for f in fichiers:
        if f.endswith(".py") and f not in exclusions:
            chemin_module = Path(chemin) / f
            rel_path = chemin_module.relative_to(RACINE)
            module_name = str(rel_path.with_suffix("")).replace(os.sep, ".")
            dossier = chemin_module.parent.name
            modules.append((dossier, module_name, f))

print(f"\n{len(modules)} modules Python trouvés...")

# --- Génération des docs ---
print("\nGénération des documentations HTML...\n")
docs_crees = []

for dossier, module_name, nom_fichier in modules:
    try:
        print(f"  - {module_name}")
        result = subprocess.run(
            ["python", "-m", "pydoc", "-w", module_name], 
            capture_output=True,
            text=True
        )
        
        html_file = Path(f"{module_name}.html")
        if html_file.exists():
            destination = DOSSIER_DOCS / html_file.name
            html_file.replace(destination)
            docs_crees.append((dossier, destination.name, module_name))
            print(f"    [OK] {html_file.name}")
        else:
            # Essayer avec le nom du fichier sans chemin
            base_name = nom_fichier.replace(".py", "")
            html_file2 = Path(f"{base_name}.html")
            if html_file2.exists():
                destination = DOSSIER_DOCS / html_file2.name
                html_file2.replace(destination)
                docs_crees.append((dossier, destination.name, base_name))
                print(f"    [OK] {html_file2.name} (alternative)")
            else:
                print(f"    [ERREUR] Fichier HTML non généré pour {module_name}")
                print(f"      Sortie pydoc: {result.stdout[:100]}")
                
    except Exception as e:
        print(f"    [ERREUR] pour {module_name} : {str(e)[:50]}")

# --- Création du fichier welcome.html ---
welcome_path = DOSSIER_DOCS / "welcome.html"
with open(welcome_path, "w", encoding="utf-8") as wf:
    wf.write("""<!DOCTYPE html>
<html>
<head>
<meta charset='utf-8'>
<title>DreamPark - Bienvenue</title>
<style>
body {
    font-family: 'Segoe UI', sans-serif;
    background: #f4f6f8;
    color: #333;
    margin: 0;
    padding: 40px;
    line-height: 1.6;
}
.container {
    max-width: 800px;
    margin: 0 auto;
    background: white;
    padding: 40px;
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}
h1 {
    color: #0066cc;
    text-align: center;
    border-bottom: 3px solid #0066cc;
    padding-bottom: 15px;
    margin-bottom: 30px;
}
h2 {
    color: #004c99;
    margin-top: 30px;
}
.intro-card {
    background: #eef3fa;
    padding: 25px;
    border-radius: 10px;
    border-left: 5px solid #0066cc;
    margin: 25px 0;
}
.feature-list {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 15px;
    margin: 20px 0;
}
.feature {
    background: #f8f9fa;
    padding: 15px;
    border-radius: 8px;
    border: 1px solid #e0e0e0;
}
.feature h4 {
    color: #0066cc;
    margin-top: 0;
}
code {
    background: #2d2d2d;
    color: #f8f8f2;
    padding: 3px 8px;
    border-radius: 4px;
    font-family: 'Consolas', monospace;
}
</style>
</head>
<body>
<div class="container">
    <h1>DreamPark - Documentation Technique</h1>
    
    
    <div class="intro-card">
        <h2>Bienvenue</h2>
        <p>Cette documentation technique couvre l'ensemble du système de gestion de parking intelligent DreamPark.</p>
        <p>Utilisez le menu de navigation sur la gauche pour explorer les différents modules du système.</p>
    </div>
    
    <h2>Architecture</h2>
    <p>Le système est structuré en plusieurs couches :</p>
    
    <div class="feature-list">
        <div class="feature">
            <h4>Modèles</h4>
            <p>Entités métier (Client, Parking, Place...)</p>
        </div>
        <div class="feature">
            <h4>Contrôleurs</h4>
            <p>Logique métier et coordination</p>
        </div>
        <div class="feature">
            <h4>Données</h4>
            <p>Persistance et accès aux données</p>
        </div>
        <div class="feature">
            <h4>Vues</h4>
            <p>Interface utilisateur</p>
        </div>
    </div>
    
    <h2>Comment naviguer</h2>
    <ol>
        <li>Sélectionnez un module dans le menu latéral</li>
        <li>La documentation s'affichera dans cette zone</li>
        <li>Explorez les classes, méthodes et exemples</li>
    </ol>
    
    <div style="margin-top: 40px; text-align: center; color: #666;">
        <p>Documentation générée automatiquement avec Python pydoc</p>
        <p>AUTEURS: MAITOVO kady merveille & GACUTI annie claudia</p>
        <p>© 2025 DreamPark System</p>
    </div>
</div>
</body>
</html>""")

print(f"\nFichier welcome.html créé")

# --- Création du fichier index stylisé ---
index_path = DOSSIER_DOCS / "index.html"
now = datetime.now().strftime("%d/%m/%Y %H:%M")

# Regrouper les docs par dossier
docs_par_dossier = {}
for dossier, doc_file, module_name in docs_crees:
    if dossier not in docs_par_dossier:
        docs_par_dossier[dossier] = []
    docs_par_dossier[dossier].append((doc_file, module_name))

# Style amélioré
STYLE = """
<style>
body {
    font-family: 'Segoe UI', sans-serif;
    background: #f4f6f8;
    color: #222;
    margin: 0;
    height: 100vh;
    display: flex;
    flex-direction: column;
}
header {
    background: linear-gradient(135deg, #0066cc 0%, #004c99 100%);
    color: white;
    padding: 20px 40px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    position: sticky;
    top: 0;
    z-index: 1000;
}
header h1 {
    margin: 0;
    font-size: 1.8em;
}
header p {
    margin: 5px 0 0 0;
    opacity: 0.9;
    font-size: 0.95em;
}
.main-container {
    display: flex;
    flex: 1;
    margin: 0;
    height: calc(100vh - 120px);
}
.sidebar {
    width: 280px;
    background: #fff;
    padding: 20px;
    overflow-y: auto;
    border-right: 1px solid #e0e0e0;
    box-shadow: 2px 0 5px rgba(0,0,0,0.05);
}
.sidebar h2 {
    color: #003366;
    border-bottom: 2px solid #0066cc;
    padding-bottom: 8px;
    margin: 25px 0 15px 0;
    font-size: 1.2em;
}
.sidebar h2:first-child {
    margin-top: 0;
}
.sidebar ul {
    list-style-type: none;
    padding-left: 0;
    margin-bottom: 25px;
}
.sidebar li {
    margin: 8px 0;
}
.sidebar a {
    text-decoration: none;
    color: #0077cc;
    font-weight: 500;
    display: block;
    padding: 8px 12px;
    border-radius: 6px;
    transition: all 0.2s;
    border-left: 3px solid transparent;
}
.sidebar a:hover {
    background-color: #eef3fa;
    color: #004c99;
    border-left-color: #0066cc;
    transform: translateX(3px);
}
.content {
    flex: 1;
    background: white;
    padding: 0;
    overflow: hidden;
}
.content iframe {
    width: 100%;
    height: 100%;
    border: none;
    background: #f9f9f9;
}
.footer {
    text-align: center;
    font-size: 0.85em;
    color: #777;
    padding: 15px;
    background: white;
    border-top: 1px solid #e0e0e0;
    box-shadow: 0 -2px 5px rgba(0,0,0,0.05);
}
.module-count {
    background: #0066cc;
    color: white;
    font-size: 0.8em;
    padding: 2px 8px;
    border-radius: 12px;
    margin-left: 8px;
}
.search-box {
    margin: 15px 0;
    padding: 10px;
    width: 100%;
    border: 1px solid #ddd;
    border-radius: 6px;
    font-size: 0.95em;
}
.search-box:focus {
    outline: none;
    border-color: #0066cc;
    box-shadow: 0 0 0 3px rgba(0,102,204,0.1);
}
</style>
"""

with open(index_path, "w", encoding="utf-8") as f:
    f.write("<!DOCTYPE html><html><head><meta charset='utf-8'>")
    f.write("<title>DreamPark - Documentation Générée</title>")
    f.write(STYLE)
    
    # JavaScript pour la recherche et la gestion des liens actifs
    f.write("""
    <script>
    document.addEventListener('DOMContentLoaded', function() {
        const links = document.querySelectorAll('.sidebar a');
        const searchInput = document.getElementById('moduleSearch');
        
        // Marquer le lien actif
        links.forEach(link => {
            link.addEventListener('click', function() {
                links.forEach(l => l.classList.remove('active'));
                this.classList.add('active');
                localStorage.setItem('lastClickedDoc', this.href);
            });
        });
        
        // Restaurer le dernier lien cliqué
        const lastClicked = localStorage.getItem('lastClickedDoc');
        if (lastClicked) {
            links.forEach(link => {
                if (link.href === lastClicked) {
                    link.classList.add('active');
                }
            });
        }
        
        // Fonction de recherche
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const sections = document.querySelectorAll('.sidebar > div');
            
            sections.forEach(section => {
                const items = section.querySelectorAll('li');
                let hasVisibleItems = false;
                
                items.forEach(item => {
                    const text = item.textContent.toLowerCase();
                    if (text.includes(searchTerm)) {
                        item.style.display = '';
                        hasVisibleItems = true;
                    } else {
                        item.style.display = 'none';
                    }
                });
                
                // Masquer les sections vides
                const sectionHeader = section.querySelector('h2');
                if (sectionHeader) {
                    section.style.display = hasVisibleItems ? '' : 'none';
                }
            });
        });
        
        // Initialiser avec le premier lien actif si aucun n'est stocké
        if (!lastClicked && links.length > 0) {
            links[0].classList.add('active');
        }
    });
    </script>
    """)
    
    f.write("</head><body>")
    
    # En-tête
    f.write("<header>")
    f.write("<h1>DreamPark – Documentation Technique</h1>")
    f.write(f"<p>Dernière génération : {now} • {len(docs_crees)} modules documentés</p>")
    f.write("</header>")
    
    # Conteneur principal
    f.write("<div class='main-container'>")
    
    # Sidebar
    f.write("<div class='sidebar'>")
    
    # Barre de recherche
    f.write("<input type='text' id='moduleSearch' class='search-box' placeholder='Rechercher un module...'>")
    
    # Organiser les dossiers dans un ordre logique
    dossier_order = ['model', 'controller', 'data', 'view', 'tests']
    
    for dossier in dossier_order:
        if dossier in docs_par_dossier:
            docs_list = sorted(docs_par_dossier[dossier], key=lambda x: x[1].lower())
            f.write(f"<div id='{dossier}-section'>")
            f.write(f"<h2>{dossier.title()} <span class='module-count'>{len(docs_list)}</span></h2>")
            f.write("<ul>")
            for doc_file, module_name in docs_list:
                # Nettoyer le nom pour l'affichage
                display_name = module_name.replace(f"{dossier}.", "")
                if display_name.startswith("__init__"):
                    display_name = "Init"
                elif "." in display_name:
                    display_name = display_name.split(".")[-1]
                
                f.write(f"<li><a href='{doc_file}' target='docframe' title='{module_name}'>{display_name}</a></li>")
            f.write("</ul>")
            f.write("</div>")
    
    # Ajouter les autres dossiers non listés
    for dossier in sorted(docs_par_dossier.keys()):
        if dossier not in dossier_order:
            docs_list = sorted(docs_par_dossier[dossier], key=lambda x: x[1].lower())
            f.write(f"<div>")
            f.write(f"<h2>{dossier.title()} <span class='module-count'>{len(docs_list)}</span></h2>")
            f.write("<ul>")
            for doc_file, module_name in docs_list:
                display_name = module_name.replace(f"{dossier}.", "")
                if display_name.startswith("__init__"):
                    display_name = "Init"
                f.write(f"<li><a href='{doc_file}' target='docframe' title='{module_name}'>{display_name}</a></li>")
            f.write("</ul>")
            f.write("</div>")
    
    f.write("</div>")  # Fin sidebar
    
    # Zone de contenu
    f.write("<div class='content'>")
    f.write(f"<iframe name='docframe' src='welcome.html'></iframe>")
    f.write("</div>")
    
    f.write("</div>")  # Fin main-container
    
    # Pied de page
    f.write(f"<div class='footer'>")
    f.write(f"Généré automatiquement avec Python pydoc • {now}")
    f.write("</div>")
    
    f.write("</body></html>")

print(f"\nIndex principal créé : {index_path}")
print(f"Statistiques :")
print(f"   - Total modules : {len(docs_crees)}")
for dossier in sorted(docs_par_dossier.keys()):
    count = len(docs_par_dossier[dossier])
    print(f"   - {dossier.title()} : {count}")

# Ouvrir automatiquement dans le navigateur
print(f"\nOuverture dans le navigateur...")
try:
    webbrowser.open(index_path.as_uri())
    print(f"Documentation ouverte avec succès !")
    print(f"\nAccès direct : {index_path.absolute()}")
except Exception as e:
    print(f"Impossible d'ouvrir le navigateur : {e}")
    print(f"Ouvrez manuellement : {index_path.absolute()}")

print("\nGénération terminée avec succès !")