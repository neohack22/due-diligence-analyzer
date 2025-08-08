# Analyseur de Due Diligence Tech

## Description

Application web d'analyse de due diligence technique pour projets de hackathon. L'application permet d'analyser rapidement des projets présentés via GitHub, YouTube ou Google Doc avec une évaluation technique approfondie, détection des points forts et identification des risques potentiels.

## Fonctionnalités

### 1. Formulaire d'entrée
- Champ unique pour saisir le lien du projet (GitHub, YouTube, Google Doc)
- Détection automatique du type de lien avec badge visuel
- Validation d'URL intégrée
- Interface moderne et responsive

### 2. Analyse LLM avec prompt de due diligence
L'application utilise le prompt exact suivant pour l'analyse :

```
Tu es analyste en due diligence tech.
Voici la description d'un projet présenté lors d'un hackathon.
1. Résume le projet en 2-3 phrases.
2. Liste les points forts techniques (stack, originalité, scalabilité, compétences démontrées).
3. Détecte les warning flags éventuels (technique, équipe, open source…).
4. Propose 3 questions ciblées à poser au porteur du projet lors d'un call d'intro.
Description ou contenu du projet :
{{lien_projet}}
```

### 3. Affichage des résultats
- **Résumé du projet** : Description concise en 2-3 phrases
- **Points forts techniques** : Liste avec puces vertes des avantages identifiés
- **Points d'attention** : Warning flags avec icônes d'alerte
- **Questions pour call d'intro** : 3 questions ciblées formatées clairement

## Types d'analyse supportés

### GitHub
- Analyse du code source et de l'architecture
- Évaluation des pratiques de développement
- Questions sur la monétisation et la maintenance

### YouTube
- Analyse de la démonstration vidéo
- Évaluation de l'interface utilisateur
- Questions sur l'architecture technique cachée

### Google Doc
- Analyse de la documentation et vision
- Évaluation de la planification méthodique
- Questions sur la validation technique

## Architecture technique

### Frontend
- **Framework** : React avec Vite
- **UI** : Tailwind CSS + shadcn/ui
- **Icônes** : Lucide React
- **Design** : Interface moderne et responsive

### Backend
- **Framework** : Flask avec Python
- **API** : RESTful avec CORS activé
- **Routes** :
  - `POST /api/analyze` : Analyse de projet
  - `GET /api/health` : Vérification de santé

## Déploiement

L'application est déployée et accessible à l'adresse :
**https://nghki1clnw39.manus.space**

## Utilisation

1. Accédez à l'application web
2. Collez le lien de votre projet (GitHub, YouTube ou Google Doc)
3. Cliquez sur "Analyser le projet"
4. Consultez les résultats d'analyse détaillés

## Structure des fichiers

```
due-diligence-analyzer/          # Frontend React
├── src/
│   ├── App.jsx                  # Composant principal
│   ├── App.css                  # Styles Tailwind
│   └── assets/                  # Ressources statiques
├── dist/                        # Build de production
└── package.json                 # Dépendances frontend

due-diligence-api/               # Backend Flask
├── src/
│   ├── main.py                  # Point d'entrée Flask
│   ├── routes/
│   │   └── analysis.py          # Routes d'analyse
│   └── static/                  # Frontend déployé
├── venv/                        # Environnement virtuel
└── requirements.txt             # Dépendances backend
```

## Développement local

### Frontend
```bash
cd due-diligence-analyzer
pnpm install
pnpm run dev
```

### Backend
```bash
cd due-diligence-api
source venv/bin/activate
python src/main.py
```

## Fonctionnalités avancées

- Détection automatique du type de lien avec badges visuels
- Analyses spécialisées selon le type de projet
- Interface responsive compatible mobile et desktop
- Gestion d'erreurs complète avec messages utilisateur
- Animation de chargement pendant l'analyse

## Technologies utilisées

- **Frontend** : React, Vite, Tailwind CSS, shadcn/ui, Lucide Icons
- **Backend** : Flask, Flask-CORS, Python
- **Déploiement** : Manus Cloud Platform
- **Design** : Interface moderne avec dégradés et micro-interactions

