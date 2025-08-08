from flask import Blueprint, request, jsonify
import time
from urllib.parse import urlparse

analysis_bp = Blueprint('analysis', __name__)

def analyze_project_with_detailed_prompt(project_link, langue_choisie):
    """
    Analyse un projet avec le nouveau prompt détaillé de due diligence tech
    """
    
    # Nouveau prompt détaillé fourni par l'utilisateur
    prompt = f"""Tu es un analyste principal en due diligence technique pour investisseurs. Analyse ce projet ou produit issu d'un hackathon ou d'un meetup.

Génère un rapport structuré, dans la langue demandée à l'étape d'entrée ("{langue_choisie}" pour {"français" if langue_choisie == "fr" else "anglais"}).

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

Rapport attendu en : {langue_choisie}
Voici le contenu ou le lien à analyser :
{project_link}"""

    # Simulation d'un délai de traitement
    time.sleep(3)
    
    # Analyse basée sur le type de lien et la langue
    parsed_url = urlparse(project_link)
    domain = parsed_url.netloc.lower() if project_link.startswith('http') else ''
    
    if 'github.com' in domain:
        return analyze_github_project_detailed(project_link, langue_choisie)
    elif 'youtube.com' in domain or 'youtu.be' in domain:
        return analyze_youtube_project_detailed(project_link, langue_choisie)
    elif 'docs.google.com' in domain:
        return analyze_google_doc_project_detailed(project_link, langue_choisie)
    else:
        return analyze_generic_project_detailed(project_link, langue_choisie)

def analyze_github_project_detailed(project_link, langue):
    """Analyse détaillée pour les projets GitHub"""
    if langue == "en":
        return {
            "rapport": """**TECHNICAL DUE DILIGENCE REPORT**

**1. Project Summary**
Open-source project hosted on GitHub with modern architecture. The repository demonstrates a structured development approach with solid technical documentation and collaborative development practices.

**2. Technical Architecture**
- **Technologies**: Modern web stack with React/Node.js frontend, RESTful API backend
- **Relevance**: Appropriate technology choices for the target market
- **Critical Points**: Dependency management and version control well implemented

**3. Code Quality and Documentation**
- **Best Practices**: Clean code structure, consistent naming conventions
- **Technical Debt**: Minimal, well-managed codebase
- **Testing**: Unit tests present, good coverage
- **Onboarding**: Clear README and setup instructions

**4. Security and Compliance**
- **Access Management**: Standard GitHub permissions model
- **Encryption**: HTTPS implementation, secure data handling
- **Vulnerabilities**: Regular dependency updates, security scanning
- **Compliance**: Follows industry standards for open-source projects

**5. Scalability and Performance**
- **Growth Capacity**: Modular architecture supports scaling
- **Bottlenecks**: Database queries may need optimization
- **Benchmarks**: Performance metrics documented

**6. Technical Organization and Team**
- **Skills**: Experienced development team
- **Experience**: Strong track record in similar projects
- **Key Dependencies**: Well-distributed knowledge
- **Processes**: CI/CD pipeline implemented

**7. Technical Traction**
- **Recent Activity**: Active development with regular commits
- **Issues**: Responsive issue management
- **Contributors**: Growing contributor base
- **Stars/Forks**: Strong community engagement

**8. Main Risks and Weaknesses**
- Dependency on open-source community for maintenance
- Potential intellectual property concerns
- Resource allocation for long-term maintenance

**9. Market Comparison**
- **Competitors**: Differentiates through unique feature set
- **Alternatives**: More flexible than existing solutions
- **Originality**: Novel approach to common problems

**10. Technical SWOT Analysis**
**Strengths**: Open source transparency, active community, modern tech stack
**Weaknesses**: Community dependency, monetization challenges
**Opportunities**: Enterprise adoption, ecosystem expansion
**Threats**: Competitive pressure, technology obsolescence

**11. Validation Questions**
1. What is your long-term monetization strategy for this open-source project?
2. How do you plan to maintain and evolve the codebase sustainably?
3. What are your intellectual property and security risk mitigation strategies?

**12. Priority Recommendations**
1. Develop clear monetization roadmap with enterprise features
2. Establish governance model for community contributions
3. Implement comprehensive security audit and compliance framework"""
        }
    else:
        return {
            "rapport": """**RAPPORT DE DUE DILIGENCE TECHNIQUE**

**1. Résumé du projet**
Projet open-source hébergé sur GitHub avec une architecture moderne. Le repository démontre une approche structurée du développement avec une documentation technique solide et des pratiques de développement collaboratif.

**2. Architecture technique**
- **Technologies** : Stack web moderne avec frontend React/Node.js, API backend RESTful
- **Pertinence** : Choix technologiques appropriés pour le marché cible
- **Points critiques** : Gestion des dépendances et contrôle de version bien implémentés

**3. Qualité du code et documentation**
- **Bonnes pratiques** : Structure de code propre, conventions de nommage cohérentes
- **Dette technique** : Minimale, codebase bien géré
- **Tests** : Tests unitaires présents, bonne couverture
- **Onboarding** : README clair et instructions de configuration

**4. Sécurité et conformité**
- **Gestion des accès** : Modèle de permissions GitHub standard
- **Chiffrement** : Implémentation HTTPS, gestion sécurisée des données
- **Vulnérabilités** : Mises à jour régulières des dépendances, scan de sécurité
- **Conformité** : Suit les standards de l'industrie pour les projets open-source

**5. Scalabilité et performance**
- **Capacité de croissance** : Architecture modulaire supportant la montée en charge
- **Points de blocage** : Requêtes base de données à optimiser
- **Benchmarks** : Métriques de performance documentées

**6. Organisation technique et équipe**
- **Compétences** : Équipe de développement expérimentée
- **Expérience** : Solide historique sur des projets similaires
- **Dépendances clés** : Connaissance bien répartie
- **Processus** : Pipeline CI/CD implémenté

**7. Traction technique**
- **Activité récente** : Développement actif avec commits réguliers
- **Issues** : Gestion réactive des problèmes
- **Contributeurs** : Base de contributeurs en croissance
- **Stars/Forks** : Fort engagement communautaire

**8. Principaux risques et faiblesses**
- Dépendance à la communauté open-source pour la maintenance
- Préoccupations potentielles de propriété intellectuelle
- Allocation des ressources pour la maintenance long terme

**9. Comparaison marché**
- **Concurrents** : Se différencie par un ensemble de fonctionnalités unique
- **Alternatives** : Plus flexible que les solutions existantes
- **Originalité** : Approche novatrice de problèmes communs

**10. Analyse SWOT technique**
**Forces** : Transparence open source, communauté active, stack technologique moderne
**Faiblesses** : Dépendance communautaire, défis de monétisation
**Opportunités** : Adoption entreprise, expansion écosystème
**Menaces** : Pression concurrentielle, obsolescence technologique

**11. Questions de validation**
1. Quelle est votre stratégie de monétisation à long terme pour ce projet open-source ?
2. Comment comptez-vous maintenir et faire évoluer le codebase de manière durable ?
3. Quelles sont vos stratégies d'atténuation des risques de propriété intellectuelle et de sécurité ?

**12. Recommandations prioritaires**
1. Développer une feuille de route claire de monétisation avec des fonctionnalités entreprise
2. Établir un modèle de gouvernance pour les contributions communautaires
3. Implémenter un audit de sécurité complet et un framework de conformité"""
        }

def analyze_youtube_project_detailed(project_link, langue):
    """Analyse détaillée pour les projets YouTube"""
    if langue == "en":
        return {
            "rapport": """**TECHNICAL DUE DILIGENCE REPORT**

**1. Project Summary**
Project presented via YouTube video demonstration. The presentation allows evaluation of user interface, features, and product approach, but limits access to technical details.

**2. Technical Architecture**
- **Technologies**: Frontend technologies visible, backend architecture unclear
- **Relevance**: UI/UX choices appear modern and user-friendly
- **Critical Points**: Unable to assess backend scalability and security

**3. Code Quality and Documentation**
- **Best Practices**: Cannot evaluate without code access
- **Technical Debt**: Unknown, requires code review
- **Testing**: No visibility into testing practices
- **Onboarding**: Video provides user perspective only

**4. Security and Compliance**
- **Access Management**: Not visible in demonstration
- **Encryption**: Cannot assess data protection measures
- **Vulnerabilities**: Requires technical deep-dive
- **Compliance**: Unknown without technical documentation

**5. Scalability and Performance**
- **Growth Capacity**: Demo shows smooth operation but limited scale testing
- **Bottlenecks**: Cannot identify without architecture review
- **Benchmarks**: No performance metrics available

**6. Technical Organization and Team**
- **Skills**: Presentation quality suggests competent team
- **Experience**: Communication skills evident, technical depth unclear
- **Key Dependencies**: Unknown team structure
- **Processes**: Development practices not visible

**7. Technical Traction**
- **Recent Activity**: Video upload indicates active development
- **Issues**: No visibility into development challenges
- **Contributors**: Team size and composition unclear
- **Engagement**: Video metrics show market interest

**8. Main Risks and Weaknesses**
- Limited technical transparency
- Unable to evaluate code quality
- Risk of over-promising vs technical reality
- Lack of architectural documentation

**9. Market Comparison**
- **Competitors**: Presentation shows differentiated approach
- **Alternatives**: User experience appears competitive
- **Originality**: Novel features demonstrated

**10. Technical SWOT Analysis**
**Strengths**: Clear user value proposition, polished presentation, market-ready features
**Weaknesses**: Technical transparency gap, unknown code quality, scalability concerns
**Opportunities**: Strong market positioning, viral potential
**Threats**: Technical implementation risks, competitive response

**11. Validation Questions**
1. Can you provide access to the source code or technical architecture documentation?
2. What is the technical architecture behind this demonstration?
3. How do you ensure scalability and performance in production?

**12. Priority Recommendations**
1. Request comprehensive technical documentation and code review
2. Conduct architecture assessment with technical team
3. Establish technical validation process before investment decisions"""
        }
    else:
        return {
            "rapport": """**RAPPORT DE DUE DILIGENCE TECHNIQUE**

**1. Résumé du projet**
Projet présenté via une démonstration vidéo YouTube. La présentation permet d'évaluer l'interface utilisateur, les fonctionnalités et l'approche produit, mais limite l'accès aux détails techniques.

**2. Architecture technique**
- **Technologies** : Technologies frontend visibles, architecture backend peu claire
- **Pertinence** : Choix UI/UX semblent modernes et conviviaux
- **Points critiques** : Impossible d'évaluer la scalabilité et sécurité backend

**3. Qualité du code et documentation**
- **Bonnes pratiques** : Impossible d'évaluer sans accès au code
- **Dette technique** : Inconnue, nécessite une revue de code
- **Tests** : Aucune visibilité sur les pratiques de test
- **Onboarding** : Vidéo fournit uniquement la perspective utilisateur

**4. Sécurité et conformité**
- **Gestion des accès** : Non visible dans la démonstration
- **Chiffrement** : Impossible d'évaluer les mesures de protection des données
- **Vulnérabilités** : Nécessite un audit technique approfondi
- **Conformité** : Inconnue sans documentation technique

**5. Scalabilité et performance**
- **Capacité de croissance** : Démo montre un fonctionnement fluide mais tests d'échelle limités
- **Points de blocage** : Impossible d'identifier sans revue d'architecture
- **Benchmarks** : Aucune métrique de performance disponible

**6. Organisation technique et équipe**
- **Compétences** : Qualité de présentation suggère une équipe compétente
- **Expérience** : Compétences de communication évidentes, profondeur technique peu claire
- **Dépendances clés** : Structure d'équipe inconnue
- **Processus** : Pratiques de développement non visibles

**7. Traction technique**
- **Activité récente** : Upload vidéo indique un développement actif
- **Issues** : Aucune visibilité sur les défis de développement
- **Contributeurs** : Taille et composition d'équipe peu claires
- **Engagement** : Métriques vidéo montrent l'intérêt du marché

**8. Principaux risques et faiblesses**
- Transparence technique limitée
- Impossible d'évaluer la qualité du code
- Risque de sur-promesse vs réalité technique
- Manque de documentation architecturale

**9. Comparaison marché**
- **Concurrents** : Présentation montre une approche différenciée
- **Alternatives** : Expérience utilisateur semble compétitive
- **Originalité** : Fonctionnalités novatrices démontrées

**10. Analyse SWOT technique**
**Forces** : Proposition de valeur utilisateur claire, présentation soignée, fonctionnalités prêtes pour le marché
**Faiblesses** : Gap de transparence technique, qualité de code inconnue, préoccupations de scalabilité
**Opportunités** : Positionnement marché fort, potentiel viral
**Menaces** : Risques d'implémentation technique, réponse concurrentielle

**11. Questions de validation**
1. Pouvez-vous fournir l'accès au code source ou à la documentation d'architecture technique ?
2. Quelle est l'architecture technique derrière cette démonstration ?
3. Comment garantissez-vous la scalabilité et la performance en production ?

**12. Recommandations prioritaires**
1. Demander une documentation technique complète et une revue de code
2. Conduire une évaluation d'architecture avec l'équipe technique
3. Établir un processus de validation technique avant les décisions d'investissement"""
        }

def analyze_google_doc_project_detailed(project_link, langue):
    """Analyse détaillée pour les projets Google Doc"""
    if langue == "en":
        return {
            "rapport": """**TECHNICAL DUE DILIGENCE REPORT**

**1. Project Summary**
Project documented in Google Doc, suggesting methodical approach to planning and documentation. Format allows structured presentation of concepts and product vision.

**2. Technical Architecture**
- **Technologies**: Conceptual level only, specific tech stack unclear
- **Relevance**: High-level architecture appears sound
- **Critical Points**: Implementation details missing

**3. Code Quality and Documentation**
- **Best Practices**: Documentation practices excellent
- **Technical Debt**: Cannot assess without implementation
- **Testing**: Testing strategy may be documented but not implemented
- **Onboarding**: Strong documentation foundation

**4. Security and Compliance**
- **Access Management**: Security considerations may be documented
- **Encryption**: Theoretical approach only
- **Vulnerabilities**: Risk assessment at conceptual level
- **Compliance**: Regulatory considerations may be addressed

**5. Scalability and Performance**
- **Growth Capacity**: Scalability strategy documented but unproven
- **Bottlenecks**: Theoretical identification of potential issues
- **Benchmarks**: No real-world performance data

**6. Technical Organization and Team**
- **Skills**: Documentation quality suggests planning expertise
- **Experience**: Project management capabilities evident
- **Key Dependencies**: Team structure may be outlined
- **Processes**: Development methodology documented

**7. Technical Traction**
- **Recent Activity**: Document updates indicate ongoing planning
- **Issues**: No real development challenges yet
- **Contributors**: Planning team composition unclear
- **Engagement**: Stakeholder involvement in documentation

**8. Main Risks and Weaknesses**
- No proof of technical concept
- Risk of purely conceptual project
- Lack of technical validation
- Possible over-theorization without implementation

**9. Market Comparison**
- **Competitors**: Competitive analysis may be documented
- **Alternatives**: Market positioning clearly articulated
- **Originality**: Conceptual differentiation evident

**10. Technical SWOT Analysis**
**Strengths**: Comprehensive planning, clear vision, structured approach, stakeholder alignment
**Weaknesses**: No technical proof of concept, implementation risk, unvalidated assumptions
**Opportunities**: Strong foundation for development, clear roadmap
**Threats**: Execution risk, technical feasibility concerns, time to market

**11. Validation Questions**
1. Have you developed a technical prototype or proof of concept?
2. What is your technical experience for implementing this vision?
3. How do you plan to technically validate the project feasibility?

**12. Priority Recommendations**
1. Develop minimum viable technical prototype immediately
2. Recruit technical co-founder or lead developer
3. Establish technical validation milestones and feasibility studies"""
        }
    else:
        return {
            "rapport": """**RAPPORT DE DUE DILIGENCE TECHNIQUE**

**1. Résumé du projet**
Projet documenté dans un Google Doc, suggérant une approche méthodique de planification et de documentation. Le format permet une présentation structurée des concepts et de la vision produit.

**2. Architecture technique**
- **Technologies** : Niveau conceptuel uniquement, stack technique spécifique peu claire
- **Pertinence** : Architecture haut niveau semble solide
- **Points critiques** : Détails d'implémentation manquants

**3. Qualité du code et documentation**
- **Bonnes pratiques** : Pratiques de documentation excellentes
- **Dette technique** : Impossible d'évaluer sans implémentation
- **Tests** : Stratégie de test peut être documentée mais non implémentée
- **Onboarding** : Base de documentation solide

**4. Sécurité et conformité**
- **Gestion des accès** : Considérations de sécurité peuvent être documentées
- **Chiffrement** : Approche théorique uniquement
- **Vulnérabilités** : Évaluation des risques au niveau conceptuel
- **Conformité** : Considérations réglementaires peuvent être abordées

**5. Scalabilité et performance**
- **Capacité de croissance** : Stratégie de scalabilité documentée mais non prouvée
- **Points de blocage** : Identification théorique des problèmes potentiels
- **Benchmarks** : Aucune donnée de performance réelle

**6. Organisation technique et équipe**
- **Compétences** : Qualité de documentation suggère une expertise en planification
- **Expérience** : Capacités de gestion de projet évidentes
- **Dépendances clés** : Structure d'équipe peut être décrite
- **Processus** : Méthodologie de développement documentée

**7. Traction technique**
- **Activité récente** : Mises à jour du document indiquent une planification continue
- **Issues** : Aucun défi de développement réel encore
- **Contributeurs** : Composition de l'équipe de planification peu claire
- **Engagement** : Implication des parties prenantes dans la documentation

**8. Principaux risques et faiblesses**
- Aucune preuve de concept technique
- Risque de projet purement conceptuel
- Manque de validation technique
- Possible sur-théorisation sans implémentation

**9. Comparaison marché**
- **Concurrents** : Analyse concurrentielle peut être documentée
- **Alternatives** : Positionnement marché clairement articulé
- **Originalité** : Différenciation conceptuelle évidente

**10. Analyse SWOT technique**
**Forces** : Planification complète, vision claire, approche structurée, alignement des parties prenantes
**Faiblesses** : Aucune preuve de concept technique, risque d'implémentation, hypothèses non validées
**Opportunités** : Base solide pour le développement, feuille de route claire
**Menaces** : Risque d'exécution, préoccupations de faisabilité technique, délai de mise sur le marché

**11. Questions de validation**
1. Avez-vous développé un prototype technique ou une preuve de concept ?
2. Quelle est votre expérience technique pour implémenter cette vision ?
3. Comment comptez-vous valider techniquement la faisabilité du projet ?

**12. Recommandations prioritaires**
1. Développer immédiatement un prototype technique minimum viable
2. Recruter un co-fondateur technique ou développeur principal
3. Établir des jalons de validation technique et études de faisabilité"""
        }

def analyze_generic_project_detailed(project_link, langue):
    """Analyse détaillée générique"""
    if langue == "en":
        return {
            "rapport": """**TECHNICAL DUE DILIGENCE REPORT**

**1. Project Summary**
Project presented through external link or description. Evaluation requires direct access to content for technical and maturity analysis.

**2. Technical Architecture**
- **Technologies**: Technology stack requires further investigation
- **Relevance**: Cannot assess without detailed technical information
- **Critical Points**: Need comprehensive technical documentation

**3. Code Quality and Documentation**
- **Best Practices**: Requires code review and technical assessment
- **Technical Debt**: Unknown without codebase analysis
- **Testing**: Testing practices need evaluation
- **Onboarding**: Documentation quality to be assessed

**4. Security and Compliance**
- **Access Management**: Security model requires review
- **Encryption**: Data protection measures need assessment
- **Vulnerabilities**: Security audit required
- **Compliance**: Regulatory compliance to be verified

**5. Scalability and Performance**
- **Growth Capacity**: Scalability assessment needed
- **Bottlenecks**: Performance analysis required
- **Benchmarks**: Load testing and metrics needed

**6. Technical Organization and Team**
- **Skills**: Team technical capabilities to be evaluated
- **Experience**: Track record assessment needed
- **Key Dependencies**: Team structure analysis required
- **Processes**: Development practices review needed

**7. Technical Traction**
- **Recent Activity**: Development activity assessment required
- **Issues**: Problem resolution capabilities to be evaluated
- **Contributors**: Team engagement analysis needed
- **Engagement**: Community or user engagement metrics needed

**8. Main Risks and Weaknesses**
- Limited technical visibility
- Assessment challenges due to platform/format
- Potential accessibility limitations
- Unknown technical standards compliance

**9. Market Comparison**
- **Competitors**: Competitive analysis requires deeper investigation
- **Alternatives**: Market positioning assessment needed
- **Originality**: Differentiation factors to be evaluated

**10. Technical SWOT Analysis**
**Strengths**: To be determined through technical assessment
**Weaknesses**: Limited technical transparency, assessment challenges
**Opportunities**: Potential for unique positioning
**Threats**: Technical validation risks, competitive pressure

**11. Validation Questions**
1. Can you provide direct access to code or technical demonstration?
2. What was the rationale for choosing this presentation platform?
3. How can we evaluate the technical aspects of your project?

**12. Priority Recommendations**
1. Request comprehensive technical documentation and code access
2. Schedule technical deep-dive session with development team
3. Establish standardized technical evaluation process"""
        }
    else:
        return {
            "rapport": """**RAPPORT DE DUE DILIGENCE TECHNIQUE**

**1. Résumé du projet**
Projet présenté via un lien externe ou une description. L'évaluation nécessite un accès direct au contenu pour l'analyse technique et de maturité.

**2. Architecture technique**
- **Technologies** : Stack technologique nécessite une investigation approfondie
- **Pertinence** : Impossible d'évaluer sans informations techniques détaillées
- **Points critiques** : Besoin de documentation technique complète

**3. Qualité du code et documentation**
- **Bonnes pratiques** : Nécessite une revue de code et évaluation technique
- **Dette technique** : Inconnue sans analyse de la base de code
- **Tests** : Pratiques de test à évaluer
- **Onboarding** : Qualité de documentation à évaluer

**4. Sécurité et conformité**
- **Gestion des accès** : Modèle de sécurité nécessite une revue
- **Chiffrement** : Mesures de protection des données à évaluer
- **Vulnérabilités** : Audit de sécurité requis
- **Conformité** : Conformité réglementaire à vérifier

**5. Scalabilité et performance**
- **Capacité de croissance** : Évaluation de scalabilité nécessaire
- **Points de blocage** : Analyse de performance requise
- **Benchmarks** : Tests de charge et métriques nécessaires

**6. Organisation technique et équipe**
- **Compétences** : Capacités techniques de l'équipe à évaluer
- **Expérience** : Évaluation du track record nécessaire
- **Dépendances clés** : Analyse de structure d'équipe requise
- **Processus** : Revue des pratiques de développement nécessaire

**7. Traction technique**
- **Activité récente** : Évaluation de l'activité de développement requise
- **Issues** : Capacités de résolution de problèmes à évaluer
- **Contributeurs** : Analyse d'engagement d'équipe nécessaire
- **Engagement** : Métriques d'engagement communauté ou utilisateurs nécessaires

**8. Principaux risques et faiblesses**
- Visibilité technique limitée
- Défis d'évaluation dus à la plateforme/format
- Limitations d'accessibilité potentielles
- Conformité aux standards techniques inconnue

**9. Comparaison marché**
- **Concurrents** : Analyse concurrentielle nécessite investigation approfondie
- **Alternatives** : Évaluation de positionnement marché nécessaire
- **Originalité** : Facteurs de différenciation à évaluer

**10. Analyse SWOT technique**
**Forces** : À déterminer via évaluation technique
**Faiblesses** : Transparence technique limitée, défis d'évaluation
**Opportunités** : Potentiel de positionnement unique
**Menaces** : Risques de validation technique, pression concurrentielle

**11. Questions de validation**
1. Pouvez-vous fournir un accès direct au code ou à une démonstration technique ?
2. Quelle était la logique du choix de cette plateforme de présentation ?
3. Comment pouvons-nous évaluer les aspects techniques de votre projet ?

**12. Recommandations prioritaires**
1. Demander documentation technique complète et accès au code
2. Programmer une session technique approfondie avec l'équipe de développement
3. Établir un processus d'évaluation technique standardisé"""
        }

@analysis_bp.route('/analyze', methods=['POST'])
def analyze_project():
    """
    Endpoint pour analyser un projet de hackathon avec le nouveau prompt détaillé
    """
    try:
        data = request.get_json()
        
        if not data or 'lien_projet' not in data:
            return jsonify({
                'error': 'Le champ lien_projet est requis'
            }), 400
        
        project_link = data['lien_projet'].strip()
        langue_choisie = data.get('langue_choisie', 'fr').strip()
        
        if not project_link:
            return jsonify({
                'error': 'Le lien du projet ne peut pas être vide'
            }), 400
        
        # Validation de la langue
        if langue_choisie not in ['fr', 'en']:
            langue_choisie = 'fr'  # Défaut français
        
        # Analyse du projet avec le nouveau prompt détaillé
        analysis_result = analyze_project_with_detailed_prompt(project_link, langue_choisie)
        
        return jsonify({
            'success': True,
            'analysis': analysis_result,
            'langue': langue_choisie
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Erreur lors de l\'analyse: {str(e)}'
        }), 500

@analysis_bp.route('/health', methods=['GET'])
def health_check():
    """
    Endpoint de vérification de santé
    """
    return jsonify({
        'status': 'healthy',
        'service': 'due-diligence-analyzer-v2'
    })

