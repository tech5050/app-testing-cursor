import React, { useState, useEffect } from 'react';
import { Button } from './ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { 
  Sparkles, 
  ChevronLeft, 
  ChevronRight, 
  Download, 
  FileText, 
  Globe, 
  Presentation,
  Loader2,
  Brain,
  Wifi,
  WifiOff
} from 'lucide-react';

const SlideGenerator = () => {
  const [topic, setTopic] = useState('');
  const [selectedModel, setSelectedModel] = useState('gemini');
  const [onlineMode, setOnlineMode] = useState(true);
  const [isGenerating, setIsGenerating] = useState(false);
  const [presentation, setPresentation] = useState(null);
  const [currentSlide, setCurrentSlide] = useState(0);
  const [availableModels, setAvailableModels] = useState([]);
  const [error, setError] = useState(null);

  // Fetch available models on component mount
  useEffect(() => {
    fetchAvailableModels();
  }, []);

  const fetchAvailableModels = async () => {
    try {
      const response = await fetch('/api/slides/models');
      const data = await response.json();
      if (data.success) {
        setAvailableModels(data.models);
      }
    } catch (error) {
      console.error('Failed to fetch models:', error);
      // Set default models if API fails
      setAvailableModels([
        { key: 'gemini', name: 'Gemini Pro', type: 'google' },
        { key: 'deepseek-r1', name: 'DeepSeek R1', type: 'openrouter' },
        { key: 'deepseek-v3', name: 'DeepSeek V3', type: 'openrouter' }
      ]);
    }
  };

  const generateSlides = async () => {
    if (!topic.trim()) {
      setError('Please enter a topic for your presentation');
      return;
    }

    setIsGenerating(true);
    setError(null);

    try {
      const response = await fetch('/api/slides/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          topic: topic.trim(),
          model: selectedModel,
          online_mode: onlineMode,
        }),
      });

      const data = await response.json();

      if (data.success) {
        setPresentation(data.presentation);
        setCurrentSlide(0);
      } else {
        setError(data.error || 'Failed to generate slides');
      }
    } catch (error) {
      console.error('Error generating slides:', error);
      setError('Failed to connect to the server. Please try again.');
    } finally {
      setIsGenerating(false);
    }
  };

  const exportPresentation = async (format) => {
    if (!presentation) return;

    try {
      const response = await fetch(`/api/slides/export/${format}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          presentation: presentation,
        }),
      });

      if (response.ok) {
        // Create download link
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.style.display = 'none';
        a.href = url;
        a.download = `${presentation.title}.${format}`;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
      } else {
        setError(`Failed to export presentation as ${format.toUpperCase()}`);
      }
    } catch (error) {
      console.error('Export error:', error);
      setError(`Failed to export presentation as ${format.toUpperCase()}`);
    }
  };

  const nextSlide = () => {
    if (presentation && currentSlide < presentation.slides.length - 1) {
      setCurrentSlide(currentSlide + 1);
    }
  };

  const prevSlide = () => {
    if (currentSlide > 0) {
      setCurrentSlide(currentSlide - 1);
    }
  };

  const currentSlideData = presentation?.slides?.[currentSlide];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-4">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <div className="flex items-center justify-center gap-2 mb-4">
            <Sparkles className="w-8 h-8 text-blue-600" />
            <h1 className="text-4xl font-bold text-gray-900">AI Slide Generator</h1>
          </div>
          <p className="text-gray-600 text-lg">
            Create professional presentations with AI-powered content generation
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Input Panel */}
          <Card className="h-fit">
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Brain className="w-5 h-5" />
                Generate Presentation
              </CardTitle>
              <CardDescription>
                Enter your topic and customize generation settings
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              {/* Topic Input */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Presentation Topic
                </label>
                <textarea
                  value={topic}
                  onChange={(e) => setTopic(e.target.value)}
                  placeholder="Enter your presentation topic or detailed outline..."
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
                  rows="4"
                />
              </div>

              {/* Model Selection */}
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  AI Model
                </label>
                <select
                  value={selectedModel}
                  onChange={(e) => setSelectedModel(e.target.value)}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  {availableModels.map((model) => (
                    <option key={model.key} value={model.key}>
                      {model.name} ({model.type})
                    </option>
                  ))}
                </select>
              </div>

              {/* Online/Offline Toggle */}
              <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center gap-2">
                  {onlineMode ? (
                    <Wifi className="w-5 h-5 text-green-500" />
                  ) : (
                    <WifiOff className="w-5 h-5 text-gray-500" />
                  )}
                  <span className="font-medium">
                    {onlineMode ? 'Online Mode' : 'Offline Mode'}
                  </span>
                </div>
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => setOnlineMode(!onlineMode)}
                >
                  {onlineMode ? 'Switch to Offline' : 'Switch to Online'}
                </Button>
              </div>

              {/* Generate Button */}
              <Button
                onClick={generateSlides}
                disabled={isGenerating || !topic.trim()}
                className="w-full"
                size="lg"
              >
                {isGenerating ? (
                  <>
                    <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                    Generating Slides...
                  </>
                ) : (
                  <>
                    <Sparkles className="w-4 h-4 mr-2" />
                    Generate Slides
                  </>
                )}
              </Button>

              {/* Error Display */}
              {error && (
                <div className="p-3 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm">
                  {error}
                </div>
              )}

              {/* Export Options */}
              {presentation && (
                <div className="mt-6 pt-6 border-t">
                  <h3 className="font-medium text-gray-700 mb-3">Export Options</h3>
                  <div className="grid grid-cols-3 gap-2">
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => exportPresentation('pptx')}
                      className="flex flex-col items-center gap-1 h-auto py-3"
                    >
                      <Presentation className="w-4 h-4" />
                      PPTX
                    </Button>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => exportPresentation('pdf')}
                      className="flex flex-col items-center gap-1 h-auto py-3"
                    >
                      <FileText className="w-4 h-4" />
                      PDF
                    </Button>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => exportPresentation('html')}
                      className="flex flex-col items-center gap-1 h-auto py-3"
                    >
                      <Globe className="w-4 h-4" />
                      HTML
                    </Button>
                  </div>
                </div>
              )}
            </CardContent>
          </Card>

          {/* Slide Preview Panel */}
          <Card className="h-fit">
            <CardHeader>
              <CardTitle className="flex items-center justify-between">
                <span className="flex items-center gap-2">
                  <Presentation className="w-5 h-5" />
                  Slide Preview
                </span>
                {presentation && (
                  <span className="text-sm font-normal text-gray-500">
                    {currentSlide + 1} of {presentation.slides.length}
                  </span>
                )}
              </CardTitle>
            </CardHeader>
            <CardContent>
              {presentation ? (
                <div className="space-y-4">
                  {/* Slide Content */}
                  <div className="bg-white border-2 border-gray-200 rounded-lg p-6 min-h-[400px] shadow-inner">
                    <h2 className="text-2xl font-bold text-gray-900 mb-4 border-b-2 border-blue-500 pb-2">
                      {currentSlideData?.title}
                    </h2>
                    <div className="space-y-3">
                      {currentSlideData?.content?.map((point, index) => (
                        <div key={index} className="flex items-start gap-3">
                          <div className="w-2 h-2 bg-blue-500 rounded-full mt-2 flex-shrink-0" />
                          <p className="text-gray-700 leading-relaxed">{point}</p>
                        </div>
                      ))}
                    </div>
                    {currentSlideData?.image_concept && (
                      <div className="mt-6 p-3 bg-gray-50 border-l-4 border-blue-500 rounded">
                        <p className="text-sm text-gray-600">
                          <span className="font-medium">Visual Concept:</span> {currentSlideData.image_concept}
                        </p>
                      </div>
                    )}
                  </div>

                  {/* Navigation */}
                  <div className="flex items-center justify-between">
                    <Button
                      variant="outline"
                      onClick={prevSlide}
                      disabled={currentSlide === 0}
                    >
                      <ChevronLeft className="w-4 h-4 mr-1" />
                      Previous
                    </Button>
                    
                    <div className="flex gap-1">
                      {presentation.slides.map((_, index) => (
                        <button
                          key={index}
                          onClick={() => setCurrentSlide(index)}
                          className={`w-3 h-3 rounded-full transition-colors ${
                            index === currentSlide
                              ? 'bg-blue-500'
                              : 'bg-gray-300 hover:bg-gray-400'
                          }`}
                        />
                      ))}
                    </div>

                    <Button
                      variant="outline"
                      onClick={nextSlide}
                      disabled={currentSlide === presentation.slides.length - 1}
                    >
                      Next
                      <ChevronRight className="w-4 h-4 ml-1" />
                    </Button>
                  </div>

                  {/* Presentation Info */}
                  <div className="text-xs text-gray-500 text-center space-y-1">
                    <p><strong>Title:</strong> {presentation.title}</p>
                    <p><strong>Generated:</strong> {new Date(presentation.generated_at).toLocaleString()}</p>
                    <p><strong>Model:</strong> {presentation.model_used} | <strong>Mode:</strong> {presentation.online_mode ? 'Online' : 'Offline'}</p>
                  </div>
                </div>
              ) : (
                <div className="flex flex-col items-center justify-center min-h-[400px] text-gray-500">
                  <Presentation className="w-16 h-16 mb-4 opacity-50" />
                  <p className="text-lg font-medium">No slides generated yet</p>
                  <p className="text-sm">Enter a topic and click "Generate Slides" to get started</p>
                </div>
              )}
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
};

export default SlideGenerator;