# Analyseur de Due Diligence Tech - Version 2.0

## Nouveautés de la Version 2.0

### 🆕 Prompt LLM Détaillé
L'application utilise maintenant le prompt complet de due diligence technique avec **12 sections structurées** :

1. **Résumé du projet** en 2-3 phrases
2. **Architecture technique** : technologies, pertinence, points critiques
3. **Qualité du code et documentation** : bonnes pratiques, dette technique, tests, onboarding
4. **Sécurité et conformité** : gestion des accès, chiffrement, vulnérabilités, conformité
5. **Scalabilité et performance** : capacité de croissance, points de blocage, benchmarks
6. **Organisation technique et équipe** : compétences, expérience, dépendances, processus
7. **Traction technique** : activité récente, issues, contributeurs, engagement
8. **Principaux risques et faiblesses** identifiés
9. **Comparaison marché** : concurrents, alternatives, originalité
10. **Tableau SWOT technique** (Forces, Faiblesses, Opportunités, Menaces)
11. **3 questions de validation** pour l'équipe
12. **3 recommandations prioritaires** et plan d'action

### 🌍 Support Multilingue
- **Français** : Rapport complet en français
- **English** : Rapport complet en anglais
- Sélection via boutons radio dans l'interface

### 📝 Champ d'Entrée Étendu
- **Nouveau label** : "Lien ou description du projet"
- **Support étendu** : GitHub, YouTube, Google Doc, ou description textuelle
- **Détection automatique** du type avec badges visuels

## Fonctionnalités Complètes

### Interface Utilisateur
- **Design moderne** avec Tailwind CSS et shadcn/ui
- **Responsive** : Compatible mobile et desktop
- **Badges intelligents** : Détection automatique GitHub/YouTube/Google Doc
- **Sélection de langue** : Boutons radio FR/EN avec drapeaux
- **Animation de chargement** pendant l'analyse

### Analyses Spécialisées
- **GitHub** : Analyse du code source, architecture, pratiques de développement
- **YouTube** : Analyse de démonstration vidéo, interface utilisateur
- **Google Doc** : Analyse de documentation, vision, planification
- **Générique** : Analyse adaptée pour tout autre type de contenu

### Rapport de Due Diligence
- **Format professionnel** : Structuré pour investisseurs et équipes techniques
- **Analyse SWOT** : Forces, faiblesses, opportunités, menaces
- **Questions ciblées** : 3 questions pour valider maturité et vision
- **Recommandations** : 3 actions prioritaires avec plan d'action
- **Comparaison marché** : Positionnement concurrentiel

## Architecture Technique

### Frontend (React + Vite)
```
due-diligence-analyzer/
├── src/
│   ├── App.jsx                  # Composant principal avec nouveaux champs
│   ├── App.css                  # Styles Tailwind mis à jour
│   └── components/ui/           # Composants shadcn/ui
├── dist/                        # Build de production
└── package.json                 # Dépendances frontend
```

### Backend (Flask + Python)
```
due-diligence-api/
├── src/
│   ├── main.py                  # Point d'entrée Flask
│   ├── routes/
│   │   └── analysis.py          # API mise à jour avec nouveau prompt
│   └── static/                  # Frontend déployé
├── venv/                        # Environnement virtuel
└── requirements.txt             # Dépendances backend
```

## Déploiement

### URL de Production
**https://8xhpiqcldk67.manus.space**

### Fonctionnalités Testées
- ✅ Analyse GitHub en français et anglais
- ✅ Analyse YouTube en français et anglais  
- ✅ Analyse Google Doc en français et anglais
- ✅ Détection automatique des types de liens
- ✅ Sélection de langue fonctionnelle
- ✅ Rapport détaillé avec 12 sections
- ✅ Interface responsive et moderne

## Utilisation

### 1. Accès à l'Application
Rendez-vous sur : **https://8xhpiqcldk67.manus.space**

### 2. Saisie du Projet
- Collez le lien de votre projet (GitHub, YouTube, Google Doc)
- Ou saisissez une description textuelle du projet
- Le badge du type de projet apparaît automatiquement

### 3. Sélection de la Langue
- Choisissez **🇫🇷 Français** pour un rapport en français
- Choisissez **🇺🇸 English** pour un rapport en anglais

### 4. Génération du Rapport
- Cliquez sur **"Générer le rapport de due diligence"**
- Attendez 3 secondes pour l'analyse complète
- Consultez le rapport structuré avec les 12 sections

## Prompt LLM Utilisé

```
Tu es un analyste principal en due diligence technique pour investisseurs. Analyse ce projet ou produit issu d'un hackathon ou d'un meetup.

Génère un rapport structuré, dans la langue demandée à l'étape d'entrée ("fr" pour français, "en" pour anglais).

1. Résumé du projet en 2-3 phrases.
2. Architecture technique : technologies (langages, frameworks, bases de données, outils cloud/devops, API…), pertinence des choix, points critiques.
3. Qualité du code et documentation : bonnes pratiques, dette technique, tests, onboarding.
4. Sécurité et conformité : gestion des accès, chiffrement, faiblesses ou points d'attention, conformité aux normes sectorielles.
5. Scalabilité et performance : capacité à supporter la croissance, points de blocage, benchmarks existants.
6. Organisation technique et équipe : compétences, expérience, dépendance à des profils clés, process (CI/CD, gestion releases).
7. Traction technique : activité récente (commits, issues, contributeurs actifs, stars/forks si open source).
8. Principaux risques et faiblesses identifiés.
9. Comparaison rapide aux solutions concurrentes ou alternatives du marché, originalité/différenciation.
10. Tableau SWOT technique (Forces, Faiblesses, Opportunités, Menaces).
11. 3 questions à poser à l'équipe pour valider maturité et vision.
12. 3 recommandations prioritaires et plan d'action.

Rapport attendu en : {{langue_choisie}}
Voici le contenu ou le lien à analyser :
{{lien_projet}}
```

## Avantages de la Version 2.0

### Pour les Investisseurs
- **Rapport professionnel** utilisable tel quel
- **Analyse SWOT** pour évaluation rapide
- **Questions de validation** prêtes pour les calls
- **Recommandations actionables** avec plan d'action

### Pour les Équipes Techniques
- **Évaluation complète** de l'architecture et du code
- **Identification des risques** techniques et de sécurité
- **Benchmarking** avec les solutions concurrentes
- **Roadmap technique** avec recommandations prioritaires

### Pour l'International
- **Support bilingue** français/anglais
- **Adaptation culturelle** des analyses
- **Flexibilité** pour VCs, corporates, startups internationales

## Technologies Utilisées

- **Frontend** : React 18, Vite, Tailwind CSS, shadcn/ui, Lucide Icons
- **Backend** : Flask, Flask-CORS, Python 3.11
- **UI/UX** : Design moderne avec dégradés, micro-interactions, responsive
- **Déploiement** : Manus Cloud Platform
- **Multilingue** : Support natif FR/EN avec analyses adaptées

## Évolutions Futures Possibles

- Support de langues supplémentaires (ES, DE, IT)
- Intégration API GitHub pour analyse de code en temps réel
- Export PDF des rapports
- Historique des analyses
- Collaboration multi-utilisateurs
- Intégration avec outils de VC (Airtable, Notion, etc.)

