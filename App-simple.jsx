import { useState } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Label } from '@/components/ui/label.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import { RadioGroup, RadioGroupItem } from '@/components/ui/radio-group.jsx'
import { AlertCircle, Search, Github, Youtube, FileText, Loader2, Globe, CheckCircle, AlertTriangle } from 'lucide-react'
import './App.css'

function App() {
  const [lienProjet, setLienProjet] = useState('')
  const [langueChoisie, setLangueChoisie] = useState('fr')
  const [isAnalyzing, setIsAnalyzing] = useState(false)
  const [analysisResult, setAnalysisResult] = useState(null)
  const [error, setError] = useState('')

  // Textes multilingues pour l'interface
  const texts = {
    fr: {
      title: "Analyseur de Due Diligence Tech",
      subtitle: "Analyse approfondie de projets tech issus de hackathons ou meetups avec rapport structuré pour investisseurs et équipes techniques.",
      formTitle: "Analyse de Projet",
      formDescription: "Analysez un projet ou produit avec un rapport détaillé de due diligence technique",
      projectLabel: "Lien ou description du projet",
      projectPlaceholder: "https://github.com/user/project ou https://youtube.com/watch?v=... ou description du projet",
      languageLabel: "Langue du rapport",
      frenchLabel: "🇫🇷 Français",
      englishLabel: "🇺🇸 English",
      analyzeButton: "Générer le rapport de due diligence",
      analyzingButton: "Analyse en cours...",
      reportTitle: "Rapport de Due Diligence Technique",
      reportDescription: "Analyse approfondie et recommandations pour le projet",
      errorEmpty: "Veuillez saisir un lien ou une description de projet"
    },
    en: {
      title: "Tech Due Diligence Analyzer",
      subtitle: "In-depth analysis of tech projects from hackathons or meetups with structured reports for investors and technical teams.",
      formTitle: "Project Analysis",
      formDescription: "Analyze a project or product with a detailed technical due diligence report",
      projectLabel: "Project link or description",
      projectPlaceholder: "https://github.com/user/project or https://youtube.com/watch?v=... or project description",
      languageLabel: "Report language",
      frenchLabel: "🇫🇷 Français",
      englishLabel: "🇺🇸 English",
      analyzeButton: "Generate due diligence report",
      analyzingButton: "Analyzing...",
      reportTitle: "Technical Due Diligence Report",
      reportDescription: "In-depth analysis and recommendations for the project",
      errorEmpty: "Please enter a project link or description"
    }
  }

  const t = texts[langueChoisie]

  const detectLinkType = (url) => {
    if (url.includes('github.com')) return { type: 'GitHub', icon: Github, color: 'bg-gray-900' }
    if (url.includes('youtube.com') || url.includes('youtu.be')) return { type: 'YouTube', icon: Youtube, color: 'bg-red-600' }
    if (url.includes('docs.google.com')) return { type: 'Google Doc', icon: FileText, color: 'bg-blue-600' }
    return { type: 'Lien', icon: FileText, color: 'bg-gray-600' }
  }

  const validateUrl = (url) => {
    try {
      new URL(url)
      return true
    } catch {
      return false
    }
  }

  // Fonction pour formater le texte Markdown en HTML simple
  const formatMarkdownText = (text) => {
    if (!text) return ''
    
    return text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/^# (.*$)/gm, '<h1 class="text-2xl font-bold text-gray-900 mb-4 border-b pb-2">$1</h1>')
      .replace(/^## (.*$)/gm, '<h2 class="text-xl font-semibold text-gray-800 mb-3 mt-6">$1</h2>')
      .replace(/^### (.*$)/gm, '<h3 class="text-lg font-medium text-gray-700 mb-2 mt-4">$1</h3>')
      .replace(/^- (.*$)/gm, '<li class="text-gray-700 ml-2">$1</li>')
      .replace(/^\d+\. (.*$)/gm, '<li class="text-gray-700 ml-2">$1</li>')
      .replace(/\n\n/g, '</p><p class="text-gray-700 mb-3 leading-relaxed">')
      .replace(/^(?!<[h|l])/gm, '<p class="text-gray-700 mb-3 leading-relaxed">')
      .replace(/(?<!>)$/gm, '</p>')
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    
    if (!lienProjet.trim()) {
      setError(t.errorEmpty)
      return
    }

    setIsAnalyzing(true)
    
    try {
      // Appel à l'API backend réelle
      const response = await fetch('http://localhost:5000/api/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          lien_projet: lienProjet,
          langue_choisie: langueChoisie
        })
      })

      if (!response.ok) {
        const errorText = await response.text()
        let errorData
        try {
          errorData = JSON.parse(errorText)
        } catch {
          errorData = { error: `Erreur HTTP ${response.status}: ${errorText}` }
        }
        throw new Error(errorData.error || 'Erreur lors de l\'analyse')
      }

      const data = await response.json()
      
      if (data.success && data.analysis) {
        setAnalysisResult(data.analysis)
      } else {
        throw new Error('Réponse invalide du serveur')
      }
    } catch (err) {
      setError(err.message || 'Erreur lors de l\'analyse du projet')
    } finally {
      setIsAnalyzing(false)
    }
  }

  const linkInfo = lienProjet ? detectLinkType(lienProjet) : null

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-4">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            {t.title}
          </h1>
          <p className="text-lg text-gray-600 max-w-2xl mx-auto">
            {t.subtitle}
          </p>
        </div>

        {/* Formulaire principal */}
        <Card className="mb-8 shadow-lg">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Search className="h-5 w-5" />
              {t.formTitle}
            </CardTitle>
            <CardDescription>
              {t.formDescription}
            </CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-6">
              <div className="space-y-2">
                <Label htmlFor="lien-projet">{t.projectLabel}</Label>
                <div className="relative">
                  <Input
                    id="lien-projet"
                    type="text"
                    placeholder={t.projectPlaceholder}
                    value={lienProjet}
                    onChange={(e) => setLienProjet(e.target.value)}
                    className="pr-20"
                  />
                  {linkInfo && (
                    <Badge 
                      className={`absolute right-2 top-1/2 -translate-y-1/2 ${linkInfo.color} text-white`}
                    >
                      <linkInfo.icon className="h-3 w-3 mr-1" />
                      {linkInfo.type}
                    </Badge>
                  )}
                </div>
              </div>

              <div className="space-y-3">
                <Label className="flex items-center gap-2">
                  <Globe className="h-4 w-4" />
                  {t.languageLabel}
                </Label>
                <RadioGroup 
                  value={langueChoisie} 
                  onValueChange={setLangueChoisie}
                  className="flex gap-6"
                >
                  <div className="flex items-center space-x-2">
                    <RadioGroupItem value="fr" id="fr" />
                    <Label htmlFor="fr" className="cursor-pointer">
                      {t.frenchLabel}
                    </Label>
                  </div>
                  <div className="flex items-center space-x-2">
                    <RadioGroupItem value="en" id="en" />
                    <Label htmlFor="en" className="cursor-pointer">
                      {t.englishLabel}
                    </Label>
                  </div>
                </RadioGroup>
              </div>

              {error && (
                <div className="flex items-center gap-2 text-red-600 text-sm">
                  <AlertCircle className="h-4 w-4" />
                  {error}
                </div>
              )}

              <Button 
                type="submit" 
                className="w-full" 
                disabled={isAnalyzing}
              >
                {isAnalyzing ? (
                  <>
                    <Loader2 className="h-4 w-4 mr-2 animate-spin" />
                    {t.analyzingButton}
                  </>
                ) : (
                  <>
                    <Search className="h-4 w-4 mr-2" />
                    {t.analyzeButton}
                  </>
                )}
              </Button>
            </form>
          </CardContent>
        </Card>

        {/* Résultats d'analyse */}
        {analysisResult && (
          <Card className="shadow-lg">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <FileText className="h-5 w-5" />
                {t.reportTitle}
              </CardTitle>
              <CardDescription>
                {t.reportDescription}
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-6">
              {/* Affichage du rapport avec formatage simple */}
              <div className="prose prose-lg max-w-none">
                <div className="bg-white p-6 rounded-lg border">
                  <div 
                    className="text-gray-700 leading-relaxed"
                    dangerouslySetInnerHTML={{
                      __html: formatMarkdownText(analysisResult.rapport || analysisResult.resume || JSON.stringify(analysisResult, null, 2))
                    }}
                  />
                </div>
              </div>

              {/* Sections spécifiques si disponibles */}
              {analysisResult.swot && (
                <div className="mt-8">
                  <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
                    <CheckCircle className="h-5 w-5 text-green-600" />
                    Analyse SWOT
                  </h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {analysisResult.swot.forces && (
                      <div className="bg-green-50 p-4 rounded-lg border border-green-200">
                        <h4 className="font-medium text-green-800 mb-2 flex items-center gap-2">
                          <CheckCircle className="h-4 w-4" />
                          Forces
                        </h4>
                        <ul className="text-green-700 text-sm space-y-1">
                          {analysisResult.swot.forces.map((item, index) => (
                            <li key={index}>• {item}</li>
                          ))}
                        </ul>
                      </div>
                    )}
                    {analysisResult.swot.faiblesses && (
                      <div className="bg-red-50 p-4 rounded-lg border border-red-200">
                        <h4 className="font-medium text-red-800 mb-2 flex items-center gap-2">
                          <AlertTriangle className="h-4 w-4" />
                          Faiblesses
                        </h4>
                        <ul className="text-red-700 text-sm space-y-1">
                          {analysisResult.swot.faiblesses.map((item, index) => (
                            <li key={index}>• {item}</li>
                          ))}
                        </ul>
                      </div>
                    )}
                  </div>
                </div>
              )}

              {/* Questions recommandées */}
              {analysisResult.questions && (
                <div className="mt-8">
                  <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
                    <AlertCircle className="h-5 w-5 text-blue-600" />
                    Questions recommandées
                  </h3>
                  <div className="grid gap-3">
                    {analysisResult.questions.map((question, index) => (
                      <div key={index} className="bg-blue-50 p-4 rounded-lg border-l-4 border-blue-500">
                        <span className="font-medium text-blue-900">Q{index + 1}:</span>
                        <span className="text-blue-800 ml-2">{question}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  )
}

export default App

