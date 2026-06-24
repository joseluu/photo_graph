# Photo Graph

Visualisation interactive en arbre des répertoires contenant des photos sur les drives locaux Windows.

## Fonctionnalités

- Arbre collapsible D3.js : chaque nœud affiche le cumul de photos (dossier + sous-dossiers)
- Glisser-déposer des nœuds pour améliorer la lisibilité
- Clic droit sur un nœud : ouvrir l'explorateur Windows, copier le chemin, afficher la liste des photos
- Accessible depuis le réseau local
- Scan séparé de l'application (données mises en cache dans `scan_result.json`)

## Prérequis

- Windows 10/11
- Python 3.12+ (installé via [uv](https://github.com/astral-sh/uv))

## Installation

```powershell
# Installer uv si nécessaire
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Cloner le dépôt
git clone https://github.com/joseluu/photo_graph.git
cd photo_graph

# Créer le venv et installer les dépendances
uv venv --python 3.12
uv pip install flask --python .venv\Scripts\python.exe
```

## Usage

### 1. Scanner les photos (à relancer quand les données doivent être rafraîchies)

```powershell
.\run_scan.ps1
# ou directement :
.\.venv\Scripts\python.exe scan.py
```

Le scan explore tous les drives fixes (hors Windows, Program Files, $RECYCLE.BIN…) et génère `scan_result.json`.

### 2. Lancer l'application

```powershell
.\run_app.ps1
# ou directement :
.\.venv\Scripts\python.exe app.py
```

Ouvrir ensuite `http://localhost:5000` dans le navigateur.  
Accessible depuis le réseau local sur `http://<IP-machine>:5000`.

## Répertoires exclus du scan

`Windows`, `WinSXS`, `Program Files`, `Program Files (x86)`, `SysWOW64`, `System32`, `$RECYCLE.BIN`

## Raccourcis clavier

| Action | Geste |
|--------|-------|
| Expand/Collapse nœud | Clic gauche |
| Déplacer un nœud | Glisser-déposer |
| Menu contextuel | Clic droit |
| Fermer panneau photos / menu | `Échap` |
| Zoom / Pan | Molette / Glisser le fond |
