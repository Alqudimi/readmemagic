import { useState } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { motion } from 'framer-motion'
import { FileText, Sparkles, Github, Download, Eye, Settings } from 'lucide-react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Label } from '@/components/ui/label.jsx'
import { Textarea } from '@/components/ui/textarea.jsx'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select.jsx'
import { Badge } from '@/components/ui/badge.jsx'
import './App.css'

function App() {
  const [projectData, setProjectData] = useState({
    name: '',
    description: '',
    license: '',
    contributors: [],
    technologies: [],
    githubUrl: '',
    websiteUrl: '',
    features: [],
    installation: '',
    usage: ''
  })

  const [selectedTemplate, setSelectedTemplate] = useState('basic')
  const [generatedReadme, setGeneratedReadme] = useState('')

  const templates = [
    {
      id: 'basic',
      name: 'Basic Project',
      description: 'Simple template for basic projects',
      preview: '# Project Name\n\nDescription here...'
    },
    {
      id: 'library',
      name: 'Library/Package',
      description: 'Template for libraries and packages',
      preview: '# Library Name\n\n## Installation\n\n## Usage\n\n## API Reference'
    },
    {
      id: 'webapp',
      name: 'Web Application',
      description: 'Template for web applications',
      preview: '# App Name\n\n## Features\n\n## Screenshots\n\n## Deployment'
    },
    {
      id: 'opensource',
      name: 'Open Source',
      description: 'Template for open source projects',
      preview: '# Project Name\n\n## Contributing\n\n## Code of Conduct\n\n## License'
    }
  ]

  const licenses = [
    'MIT',
    'Apache 2.0',
    'GPL v3',
    'BSD 3-Clause',
    'ISC',
    'Mozilla Public License 2.0'
  ]

  const handleInputChange = (field, value) => {
    setProjectData(prev => ({
      ...prev,
      [field]: value
    }))
  }

  const generateReadme = async () => {
    try {
      const response = await fetch('http://localhost:5002/api/readme/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          name: projectData.name,
          description: projectData.description,
          license: projectData.license,
          installation: projectData.installation,
          usage: projectData.usage,
          features: projectData.features,
          contributors: projectData.contributors,
          githubUrl: projectData.githubUrl,
          websiteUrl: projectData.websiteUrl,
          template: selectedTemplate
        })
      })
      
      const data = await response.json()
      
      if (data.success) {
        setGeneratedReadme(data.readme)
      } else {
        console.error('Error generating README:', data.error)
        // Fallback to client-side generation
        generateReadmeClientSide()
      }
    } catch (error) {
      console.error('Error connecting to backend:', error)
      // Fallback to client-side generation
      generateReadmeClientSide()
    }
  }

  const generateReadmeClientSide = () => {
    // This is the original client-side generation as fallback
    const template = templates.find(t => t.id === selectedTemplate)
    let readme = `# ${projectData.name || 'Project Name'}\n\n`
    
    if (projectData.description) {
      readme += `${projectData.description}\n\n`
    }
    
    readme += `## Table of Contents\n\n`
    readme += `- [Installation](#installation)\n`
    readme += `- [Usage](#usage)\n`
    readme += `- [Contributing](#contributing)\n`
    readme += `- [License](#license)\n\n`
    
    if (projectData.features.length > 0) {
      readme += `## Features\n\n`
      projectData.features.forEach(feature => {
        readme += `- ${feature}\n`
      })
      readme += `\n`
    }
    
    readme += `## Installation\n\n`
    readme += projectData.installation || 'Installation instructions here...\n\n'
    
    readme += `## Usage\n\n`
    readme += projectData.usage || 'Usage instructions here...\n\n'
    
    readme += `## Contributing\n\n`
    readme += `Contributions are welcome! Please feel free to submit a Pull Request.\n\n`
    
    readme += `## License\n\n`
    readme += `This project is licensed under the ${projectData.license || 'MIT'} License.\n\n`
    
    if (projectData.contributors.length > 0) {
      readme += `## Contributors\n\n`
      projectData.contributors.forEach(contributor => {
        readme += `- ${contributor}\n`
      })
      readme += `\n`
    }
    
    readme += `---\n\n`
    readme += `*Generated with ❤️ by [ReadmeMagic](https://readmemagic.com) - © 2024 Alqudimi Technology. All rights reserved.*`
    
    setGeneratedReadme(readme)
  }

  const downloadReadme = () => {
    const element = document.createElement('a')
    const file = new Blob([generatedReadme], { type: 'text/plain' })
    element.href = URL.createObjectURL(file)
    element.download = 'README.md'
    document.body.appendChild(element)
    element.click()
    document.body.removeChild(element)
  }

  return (
    <Router>
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
        {/* Header */}
        <header className="border-b bg-white/80 backdrop-blur-sm sticky top-0 z-50">
          <div className="container mx-auto px-4 py-4">
            <div className="flex items-center justify-between">
              <motion.div 
                className="flex items-center space-x-2"
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.5 }}
              >
                <div className="bg-gradient-to-r from-blue-600 to-purple-600 p-2 rounded-lg">
                  <FileText className="h-6 w-6 text-white" />
                </div>
                <div>
                  <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                    ReadmeMagic
                  </h1>
                  <p className="text-sm text-gray-600">AI-Powered README Generator</p>
                </div>
              </motion.div>
              
              <div className="flex items-center space-x-2">
                <Badge variant="secondary" className="bg-blue-100 text-blue-800">
                  <Sparkles className="h-3 w-3 mr-1" />
                  AI-Powered
                </Badge>
                <Button variant="outline" size="sm">
                  <Github className="h-4 w-4 mr-2" />
                  GitHub
                </Button>
              </div>
            </div>
          </div>
        </header>

        {/* Main Content */}
        <main className="container mx-auto px-4 py-8">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            <Tabs defaultValue="input" className="w-full">
              <TabsList className="grid w-full grid-cols-3">
                <TabsTrigger value="input">Project Info</TabsTrigger>
                <TabsTrigger value="templates">Templates</TabsTrigger>
                <TabsTrigger value="preview">Preview & Export</TabsTrigger>
              </TabsList>

              {/* Project Information Input */}
              <TabsContent value="input" className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center">
                      <Settings className="h-5 w-5 mr-2" />
                      Project Information
                    </CardTitle>
                    <CardDescription>
                      Enter your project details to generate a professional README.md file
                    </CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div className="space-y-2">
                        <Label htmlFor="projectName">Project Name *</Label>
                        <Input
                          id="projectName"
                          placeholder="My Awesome Project"
                          value={projectData.name}
                          onChange={(e) => handleInputChange('name', e.target.value)}
                        />
                      </div>
                      
                      <div className="space-y-2">
                        <Label htmlFor="license">License</Label>
                        <Select value={projectData.license} onValueChange={(value) => handleInputChange('license', value)}>
                          <SelectTrigger>
                            <SelectValue placeholder="Select a license" />
                          </SelectTrigger>
                          <SelectContent>
                            {licenses.map(license => (
                              <SelectItem key={license} value={license}>{license}</SelectItem>
                            ))}
                          </SelectContent>
                        </Select>
                      </div>
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="description">Project Description</Label>
                      <Textarea
                        id="description"
                        placeholder="A brief description of what your project does and why it's useful..."
                        value={projectData.description}
                        onChange={(e) => handleInputChange('description', e.target.value)}
                        rows={3}
                      />
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div className="space-y-2">
                        <Label htmlFor="githubUrl">GitHub URL</Label>
                        <Input
                          id="githubUrl"
                          placeholder="https://github.com/username/repo"
                          value={projectData.githubUrl}
                          onChange={(e) => handleInputChange('githubUrl', e.target.value)}
                        />
                      </div>
                      
                      <div className="space-y-2">
                        <Label htmlFor="websiteUrl">Website URL</Label>
                        <Input
                          id="websiteUrl"
                          placeholder="https://myproject.com"
                          value={projectData.websiteUrl}
                          onChange={(e) => handleInputChange('websiteUrl', e.target.value)}
                        />
                      </div>
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="installation">Installation Instructions</Label>
                      <Textarea
                        id="installation"
                        placeholder="npm install my-project"
                        value={projectData.installation}
                        onChange={(e) => handleInputChange('installation', e.target.value)}
                        rows={3}
                      />
                    </div>

                    <div className="space-y-2">
                      <Label htmlFor="usage">Usage Instructions</Label>
                      <Textarea
                        id="usage"
                        placeholder="import MyProject from 'my-project'..."
                        value={projectData.usage}
                        onChange={(e) => handleInputChange('usage', e.target.value)}
                        rows={4}
                      />
                    </div>
                  </CardContent>
                </Card>
              </TabsContent>

              {/* Templates */}
              <TabsContent value="templates" className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle>Choose a Template</CardTitle>
                    <CardDescription>
                      Select a template that best fits your project type
                    </CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                      {templates.map(template => (
                        <motion.div
                          key={template.id}
                          whileHover={{ scale: 1.02 }}
                          whileTap={{ scale: 0.98 }}
                        >
                          <Card 
                            className={`cursor-pointer transition-all ${
                              selectedTemplate === template.id 
                                ? 'ring-2 ring-blue-500 bg-blue-50' 
                                : 'hover:shadow-md'
                            }`}
                            onClick={() => setSelectedTemplate(template.id)}
                          >
                            <CardHeader className="pb-2">
                              <CardTitle className="text-lg">{template.name}</CardTitle>
                              <CardDescription>{template.description}</CardDescription>
                            </CardHeader>
                            <CardContent>
                              <pre className="text-xs bg-gray-100 p-2 rounded overflow-hidden">
                                {template.preview}
                              </pre>
                            </CardContent>
                          </Card>
                        </motion.div>
                      ))}
                    </div>
                  </CardContent>
                </Card>
              </TabsContent>

              {/* Preview & Export */}
              <TabsContent value="preview" className="space-y-6">
                <Card>
                  <CardHeader>
                    <CardTitle className="flex items-center justify-between">
                      <span className="flex items-center">
                        <Eye className="h-5 w-5 mr-2" />
                        README Preview
                      </span>
                      <div className="flex space-x-2">
                        <Button onClick={generateReadme} className="bg-gradient-to-r from-blue-600 to-purple-600">
                          <Sparkles className="h-4 w-4 mr-2" />
                          Generate README
                        </Button>
                        {generatedReadme && (
                          <Button onClick={downloadReadme} variant="outline">
                            <Download className="h-4 w-4 mr-2" />
                            Download
                          </Button>
                        )}
                      </div>
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    {generatedReadme ? (
                      <div className="bg-gray-50 p-4 rounded-lg">
                        <pre className="whitespace-pre-wrap text-sm font-mono">
                          {generatedReadme}
                        </pre>
                      </div>
                    ) : (
                      <div className="text-center py-12 text-gray-500">
                        <FileText className="h-12 w-12 mx-auto mb-4 opacity-50" />
                        <p>Click "Generate README" to see your README.md preview</p>
                      </div>
                    )}
                  </CardContent>
                </Card>
              </TabsContent>
            </Tabs>
          </motion.div>
        </main>

        {/* Footer */}
        <footer className="border-t bg-white/80 backdrop-blur-sm mt-16">
          <div className="container mx-auto px-4 py-6">
            <div className="text-center text-gray-600">
              <p>© 2024 <strong>Alqudimi Technology</strong>. All rights reserved.</p>
              <p className="text-sm mt-2">
                Built with ❤️ using React, Tailwind CSS, and OpenAI
              </p>
            </div>
          </div>
        </footer>
      </div>
    </Router>
  )
}

export default App

