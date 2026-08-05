<template>
  <div class="space-y-8">
    <!-- Hero Section -->
    <div class="bg-gradient-to-r from-blue-600 to-blue-800 text-white rounded-lg shadow-lg p-8">
      <h1 class="text-4xl font-bold mb-3">AI Project Evaluator</h1>
      <p class="text-blue-100 text-lg mb-4">Multi-agent AI system for evaluating software project requirements</p>
      <div class="flex flex-wrap gap-4 text-sm">
        <div class="bg-white/20 rounded px-3 py-1">📄 Document Parsing</div>
        <div class="bg-white/20 rounded px-3 py-1">🔍 Requirement Analysis</div>
        <div class="bg-white/20 rounded px-3 py-1">🤖 AI Evaluation</div>
        <div class="bg-white/20 rounded px-3 py-1">📊 Professional Reports</div>
      </div>
    </div>

    <!-- How it works -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-4">How It Works</h2>
      <div class="grid md:grid-cols-4 gap-4">
        <div class="text-center p-4 bg-blue-50 rounded-lg">
          <div class="text-3xl mb-2">📤</div>
          <h3 class="font-semibold">1. Upload</h3>
          <p class="text-sm text-gray-600">Upload your project document (PDF, DOCX, TXT, MD)</p>
        </div>
        <div class="text-center p-4 bg-green-50 rounded-lg">
          <div class="text-3xl mb-2">🔬</div>
          <h3 class="font-semibold">2. Analyze</h3>
          <p class="text-sm text-gray-600">AI agents extract and analyze requirements</p>
        </div>
        <div class="text-center p-4 bg-purple-50 rounded-lg">
          <div class="text-3xl mb-2">📋</div>
          <h3 class="font-semibold">3. Evaluate</h3>
          <p class="text-sm text-gray-600">Multi-agent evaluation across 3 dimensions</p>
        </div>
        <div class="text-center p-4 bg-orange-50 rounded-lg">
          <div class="text-3xl mb-2">📝</div>
          <h3 class="font-semibold">4. Report</h3>
          <p class="text-sm text-gray-600">Get comprehensive evaluation report</p>
        </div>
      </div>
    </div>

    <!-- Upload Section -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-semibold mb-4 flex items-center">
        <span class="text-2xl mr-2">📄</span> Upload Document or Repository
      </h2>
      
      <!-- Tab selector -->
      <div class="flex border-b mb-4">
        <button
          @click="uploadType = 'file'"
          :class="uploadType === 'file' ? 'border-b-2 border-blue-600 text-blue-600' : 'text-gray-500 hover:text-gray-700'"
          class="px-4 py-2 font-medium"
        >📁 File Upload</button>
        <button
          @click="uploadType = 'repo'"
          :class="uploadType === 'repo' ? 'border-b-2 border-blue-600 text-blue-600' : 'text-gray-500 hover:text-gray-700'"
          class="px-4 py-2 font-medium"
        >🔗 Git Repository</button>
      </div>
      
      <!-- File Upload -->
      <div v-if="uploadType === 'file'" class="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center hover:border-blue-500 transition-colors">
        <input
          type="file"
          @change="handleFileSelect"
          accept=".pdf,.docx,.txt,.md"
          class="hidden"
          id="file-input"
        />
        <label for="file-input" class="cursor-pointer">
          <div class="text-4xl mb-3">📁</div>
          <p class="text-gray-600 mb-2">Click to upload or drag and drop</p>
          <p class="text-sm text-gray-400">PDF, DOCX, TXT, MD</p>
        </label>
      </div>
      <div v-if="uploadType === 'file' && file" class="mt-4 p-3 bg-blue-50 rounded-lg flex justify-between items-center">
        <span class="text-sm text-gray-700">{{ file.name }}</span>
        <button @click="file = null" class="text-red-600 hover:text-red-700 text-sm">Remove</button>
      </div>
      
      <!-- Repository URL -->
      <div v-if="uploadType === 'repo'" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Repository URL</label>
          <input
            v-model="repoUrl"
            type="text"
            class="w-full border border-gray-300 rounded-lg p-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            placeholder="https://github.com/username/repo"
          />
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">Branch (optional)</label>
          <input
            v-model="repoBranch"
            type="text"
            class="w-full border border-gray-300 rounded-lg p-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            placeholder="main"
          />
        </div>
      </div>
      <button
        @click="uploadDocument"
        :disabled="(!file && uploadType === 'file') || (!repoUrl && uploadType === 'repo') || uploading"
        class="mt-4 w-full bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed font-semibold transition-colors"
      >
        {{ uploading ? '⏳ Processing...' : '🚀 Upload & Parse' }}
      </button>
    </div>

    <!-- Parsed Document Section -->
    <div v-if="parsedText" class="bg-white rounded-lg shadow p-6 border-l-4 border-green-500">
      <h2 class="text-xl font-semibold mb-4 flex items-center">
        <span class="text-2xl mr-2">✅</span> Document Parsed Successfully
      </h2>
      <div class="bg-gray-50 rounded p-4 mb-4">
        <p class="text-sm text-gray-600 mb-2"><strong>Preview:</strong></p>
        <p class="text-gray-700">{{ parsedText.substring(0, 300) }}...</p>
        <p class="text-sm text-gray-500 mt-2">{{ parsedText.split(' ').length }} words extracted</p>
      </div>
      <button
        @click="evaluateProject"
        :disabled="evaluating"
        class="w-full bg-green-600 text-white px-6 py-3 rounded-lg hover:bg-green-700 disabled:bg-gray-400 disabled:cursor-not-allowed font-semibold transition-colors"
      >
        {{ evaluating ? '⏳ Evaluating...' : '🤖 Evaluate Project' }}
      </button>
    </div>

    <!-- Company Context Section -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-semibold mb-4 flex items-center">
        <span class="text-2xl mr-2">🏢</span> Company Context (Optional)
      </h2>
      <p class="text-gray-600 text-sm mb-4">Add company documents, standards, or guidelines for RAG-enhanced evaluation</p>
      <textarea
        v-model="companyDocText"
        placeholder="Paste company documents, coding standards, security policies, or any context that should inform the evaluation..."
        class="w-full border border-gray-300 rounded-lg p-4 h-40 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
      ></textarea>
    </div>

    <!-- Evaluation Results Section -->
    <div v-if="evaluationResult" class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-semibold mb-4 flex items-center">
        <span class="text-2xl mr-2">📊</span> Evaluation Report
      </h2>
      
      <!-- Score Cards -->
      <div class="grid md:grid-cols-3 gap-4 mb-6">
        <div class="bg-blue-50 rounded-lg p-4 text-center">
          <div class="text-3xl font-bold text-blue-600">{{ evaluationResult.clarity_analysis?.analysis?.clarity_score || 'N/A' }}/100</div>
          <div class="text-sm text-gray-600">Requirement Clarity</div>
        </div>
        <div class="bg-green-50 rounded-lg p-4 text-center">
          <div class="text-3xl font-bold text-green-600">{{ evaluationResult.feasibility_analysis?.analysis?.feasibility_score || 'N/A' }}/100</div>
          <div class="text-sm text-gray-600">Technical Feasibility</div>
        </div>
        <div class="bg-purple-50 rounded-lg p-4 text-center">
          <div class="text-3xl font-bold text-purple-600">{{ evaluationResult.ai_analysis?.analysis?.ai_opportunity_score || 'N/A' }}/100</div>
          <div class="text-sm text-gray-600">AI Opportunity</div>
        </div>
      </div>

      <!-- Tabs -->
      <div class="flex border-b mb-4">
        <button
          @click="tab = 'report'"
          :class="tab === 'report' ? 'border-b-2 border-blue-600 text-blue-600' : 'text-gray-500 hover:text-gray-700'"
          class="px-4 py-2 font-medium"
        >📝 Report</button>
        <button
          @click="tab = 'clarity'"
          :class="tab === 'clarity' ? 'border-b-2 border-blue-600 text-blue-600' : 'text-gray-500 hover:text-gray-700'"
          class="px-4 py-2 font-medium"
        >🔍 Clarity</button>
        <button
          @click="tab = 'feasibility'"
          :class="tab === 'feasibility' ? 'border-b-2 border-blue-600 text-blue-600' : 'text-gray-500 hover:text-gray-700'"
          class="px-4 py-2 font-medium"
        >⚙️ Feasibility</button>
        <button
          @click="tab = 'ai'"
          :class="tab === 'ai' ? 'border-b-2 border-blue-600 text-blue-600' : 'text-gray-500 hover:text-gray-700'"
          class="px-4 py-2 font-medium"
        >🤖 AI Opportunities</button>
      </div>

      <!-- Tab Content -->
      <div class="min-h-96">
        <div v-if="tab === 'report'" v-html="renderMarkdown(evaluationResult.report)" class="prose max-w-none text-gray-700"></div>
        <pre v-if="tab === 'clarity'" class="bg-gray-100 p-4 rounded-lg overflow-auto text-sm">{{ JSON.stringify(evaluationResult.clarity_analysis, null, 2) }}</pre>
        <pre v-if="tab === 'feasibility'" class="bg-gray-100 p-4 rounded-lg overflow-auto text-sm">{{ JSON.stringify(evaluationResult.feasibility_analysis, null, 2) }}</pre>
        <pre v-if="tab === 'ai'" class="bg-gray-100 p-4 rounded-lg overflow-auto text-sm">{{ JSON.stringify(evaluationResult.ai_analysis, null, 2) }}</pre>
      </div>

      <button
        @click="downloadReport"
        class="mt-6 w-full bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 font-semibold transition-colors"
      >
        📥 Download Report (Markdown)
      </button>
    </div>

    <!-- Error Banner -->
    <div v-if="error" class="bg-red-500 text-white p-4 rounded-lg flex items-center">
      <span class="text-2xl mr-3">⚠️</span>
      <div>
        <p class="font-semibold">Error</p>
        <p class="text-sm">{{ error }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const file = ref(null)
const parsedText = ref('')
const companyDocText = ref('')
const evaluationResult = ref(null)
const uploading = ref(false)
const evaluating = ref(false)
const error = ref('')
const tab = ref('report')
const uploadType = ref('file')
const repoUrl = ref('')
const repoBranch = ref('main')
const repoParsedData = ref(null)

const handleFileSelect = (event) => {
  file.value = event.target.files[0]
  error.value = ''
}

const uploadDocument = async () => {
  uploading.value = true
  error.value = ''

  try {
    if (uploadType.value === 'file') {
      if (!file.value) return
      const formData = new FormData()
      formData.append('file', file.value)
      
      const response = await axios.post('/api/upload/document', formData)
      parsedText.value = response.data.parsed_text
      repoParsedData.value = null
    } else {
      if (!repoUrl.value) return
      const response = await axios.post('/api/repository/parse', {
        repo_url: repoUrl.value,
        branch: repoBranch.value || 'main'
      })
      parsedText.value = response.data.combined_text
      repoParsedData.value = response.data.parsed_data
    }
  } catch (err) {
    error.value = err.response?.data?.detail || 'Upload failed'
  } finally {
    uploading.value = false
  }
}

const evaluateProject = async () => {
  if (!parsedText.value) return

  evaluating.value = true
  error.value = ''

  try {
    const requestData = {
      text: parsedText.value,
      company_context: companyDocText.value
    }
    
    // Add code files if from repository
    if (uploadType.value === 'repo' && repoParsedData.value) {
      requestData.code_files = repoParsedData.value.code_files
    }
    
    const response = await axios.post('/api/evaluate/project', requestData)
    
    if (response.data.success) {
      evaluationResult.value = response.data
      
      // Create a project and save the evaluation
      const projectResponse = await axios.post('/api/projects', {
        name: `Quick Evaluation - ${new Date().toLocaleDateString()}`,
        description: 'Auto-generated project from quick evaluation'
      })
      
      if (projectResponse.data.success) {
        const projectId = projectResponse.data.project_id
        
        // Create document
        const docResponse = await axios.post(`/api/projects/${projectId}/documents`, {
          project_id: projectId,
          filename: file.value ? file.value.name : (repoUrl.value ? repoUrl.value.split('/').pop() : 'uploaded_document.txt'),
          content: parsedText.value,
          parsed_text: parsedText.value
        })
        
        if (docResponse.data.success) {
          // Save evaluation
          const evalData = {
            project_id: projectId,
            document_id: docResponse.data.document_id,
            clarity_analysis: response.data.clarity_analysis,
            feasibility_analysis: response.data.feasibility_analysis,
            ai_analysis: response.data.ai_analysis,
            report: response.data.report
          }
          
          if (response.data.code_quality_analysis) {
            evalData.code_quality_analysis = response.data.code_quality_analysis
          }
          
          await axios.post(`/api/projects/${projectId}/evaluations`, evalData)
        }
      }
    }
  } catch (err) {
    error.value = err.response?.data?.detail || 'Evaluation failed'
  } finally {
    evaluating.value = false
  }
}

const renderMarkdown = (text) => {
  return text
    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
    .replace(/\*\*(.*)\*\*/gim, '<b>$1</b>')
    .replace(/\*(.*)\*/gim, '<i>$1</i>')
    .replace(/\n/gim, '<br>')
}

const downloadReport = () => {
  if (!evaluationResult.value) return

  const blob = new Blob([evaluationResult.value.report], { type: 'text/markdown' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = 'evaluation-report.md'
  a.click()
  URL.revokeObjectURL(url)
}
</script>
