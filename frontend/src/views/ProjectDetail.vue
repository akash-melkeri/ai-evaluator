<template>
  <div class="space-y-6">
    <div class="flex justify-between items-start">
      <div>
        <button @click="router.push('/projects')" class="text-blue-600 hover:text-blue-700 mb-2 inline-block">
          ← Back to Projects
        </button>
        <h1 class="text-3xl font-bold text-gray-900">{{ project?.name }}</h1>
        <p class="text-gray-600 mt-1">{{ project?.description || 'No description' }}</p>
      </div>
      <button
        @click="showUploadModal = true"
        class="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 font-semibold"
      >
        + Upload Document
      </button>
    </div>

    <!-- Documents Section -->
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-semibold mb-4">Documents</h2>
      <div v-if="loadingDocs" class="text-center py-4">
        <p class="text-gray-500">Loading documents...</p>
      </div>
      <div v-else-if="documents.length === 0" class="text-center py-8 text-gray-500">
        No documents uploaded yet
      </div>
      <div v-else class="space-y-3">
        <div
          v-for="doc in documents"
          :key="doc.id"
          class="border rounded-lg p-4 hover:bg-gray-50 cursor-pointer"
          @click="selectDocument(doc)"
        >
          <div class="flex justify-between items-center">
            <div>
              <h3 class="font-semibold text-gray-900">{{ doc.filename }}</h3>
              <p class="text-sm text-gray-500">Uploaded: {{ formatDate(doc.uploaded_at) }}</p>
            </div>
            <button
              @click.stop="deleteDocument(doc.id)"
              class="text-red-600 hover:text-red-700 text-sm"
            >
              Delete
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Evaluations Section -->
    <div v-if="selectedDocument" class="bg-white rounded-lg shadow p-6">
      <div class="flex justify-between items-center mb-4">
        <h2 class="text-xl font-semibold">Evaluations for {{ selectedDocument.filename }}</h2>
        <button
          @click="startEvaluation"
          :disabled="evaluating"
          class="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 disabled:bg-gray-400 disabled:cursor-not-allowed font-semibold"
        >
          {{ evaluating ? 'Evaluating...' : '🤖 Start Evaluation' }}
        </button>
      </div>
      <div v-if="loadingEvals" class="text-center py-4">
        <p class="text-gray-500">Loading evaluations...</p>
      </div>
      <div v-else-if="evaluationResults.length === 0" class="text-center py-8 text-gray-500">
        No evaluations yet. Click "Start Evaluation" to begin.
      </div>
      <div v-else class="space-y-4">
        <div
          v-for="evaluation in evaluationResults"
          :key="evaluation.id"
          class="border rounded-lg p-4"
        >
          <div class="flex justify-between items-center mb-3">
            <span class="text-sm text-gray-500">Created: {{ formatDate(evaluation.created_at) }}</span>
            <button
              @click="viewEvaluation(evaluation)"
              class="text-blue-600 hover:text-blue-700 text-sm"
            >
              View Report
            </button>
          </div>
          <div class="grid grid-cols-3 gap-4 text-center">
            <div class="bg-blue-50 rounded p-2">
              <div class="text-lg font-bold text-blue-600">{{ evaluation.clarity_analysis?.analysis?.clarity_score || 'N/A' }}/100</div>
              <div class="text-xs text-gray-600">Clarity</div>
            </div>
            <div class="bg-green-50 rounded p-2">
              <div class="text-lg font-bold text-green-600">{{ evaluation.feasibility_analysis?.analysis?.feasibility_score || 'N/A' }}/100</div>
              <div class="text-xs text-gray-600">Feasibility</div>
            </div>
            <div class="bg-purple-50 rounded p-2">
              <div class="text-lg font-bold text-purple-600">{{ evaluation.ai_analysis?.analysis?.ai_opportunity_score || 'N/A' }}/100</div>
              <div class="text-xs text-gray-600">AI Opportunity</div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Upload Document Modal -->
    <div v-if="showUploadModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white rounded-lg shadow-xl p-6 w-full max-w-md">
        <h2 class="text-2xl font-bold mb-4">Upload Document or Repository</h2>
        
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
        
        <div class="space-y-4">
          <!-- File Upload -->
          <div v-if="uploadType === 'file'">
            <label class="block text-sm font-medium text-gray-700 mb-1">File</label>
            <input
              type="file"
              @change="handleFileSelect"
              accept=".pdf,.docx,.txt,.md"
              class="w-full border border-gray-300 rounded-lg p-2"
            />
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
        </div>
        <div class="flex justify-end space-x-3 mt-6">
          <button
            @click="showUploadModal = false; file = null; repoUrl = ''"
            class="px-4 py-2 rounded-lg border border-gray-300 hover:bg-gray-50"
          >
            Cancel
          </button>
          <button
            @click="uploadDocument"
            :disabled="(!file && uploadType === 'file') || (!repoUrl && uploadType === 'repo') || uploading"
            class="px-4 py-2 rounded-lg bg-blue-600 text-white hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            {{ uploading ? 'Processing...' : 'Upload' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Evaluation Report Modal -->
    <div v-if="showReportModal && currentEvaluation" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 overflow-y-auto">
      <div class="bg-white rounded-lg shadow-xl p-6 w-full max-w-4xl my-8">
        <div class="flex justify-between items-center mb-4">
          <h2 class="text-2xl font-bold">Evaluation Report</h2>
          <button @click="showReportModal = false" class="text-gray-500 hover:text-gray-700 text-2xl">&times;</button>
        </div>
        <div class="max-h-96 overflow-y-auto">
          <div v-html="renderMarkdown(currentEvaluation.report)" class="prose max-w-none text-gray-700"></div>
        </div>
        <div class="flex justify-end mt-4">
          <button
            @click="downloadReport(currentEvaluation.report)"
            class="px-4 py-2 rounded-lg bg-blue-600 text-white hover:bg-blue-700"
          >
            Download Report
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import axios from 'axios'
import { marked } from 'marked'

const router = useRouter()
const route = useRoute()
const projectId = ref(parseInt(route.params.id))

const project = ref(null)
const documents = ref([])
const evaluationResults = ref([])
const selectedDocument = ref(null)
const loadingDocs = ref(false)
const loadingEvals = ref(false)

const showUploadModal = ref(false)
const showReportModal = ref(false)
const currentEvaluation = ref(null)
const file = ref(null)
const uploading = ref(false)
const evaluating = ref(false)
const companyDocText = ref('')
const uploadType = ref('file')
const repoUrl = ref('')
const repoBranch = ref('main')

const loadProject = async () => {
  try {
    const response = await axios.get(`/api/projects/${projectId.value}`)
    project.value = response.data.project
  } catch (err) {
    console.error('Failed to load project:', err)
  }
}

const loadDocuments = async () => {
  loadingDocs.value = true
  try {
    const response = await axios.get(`/api/projects/${projectId.value}/documents`)
    documents.value = response.data.documents || []
  } catch (err) {
    console.error('Failed to load documents:', err)
  } finally {
    loadingDocs.value = false
  }
}

const loadEvaluations = async () => {
  if (!selectedDocument.value) return
  loadingEvals.value = true
  try {
    const response = await axios.get(`/api/projects/${projectId.value}/evaluations`)
    evaluationResults.value = response.data.evaluations || []
  } catch (err) {
    console.error('Failed to load evaluations:', err)
  } finally {
    loadingEvals.value = false
  }
}

const selectDocument = (doc) => {
  selectedDocument.value = doc
  evaluationResults.value = []
  loadEvaluations()
}

const startEvaluation = async () => {
  if (!selectedDocument.value) return
  evaluating.value = true
  try {
    const response = await axios.post('/api/evaluate/project', {
      text: selectedDocument.value.parsed_text || selectedDocument.value.content,
      company_context: companyDocText.value || null
    })
    
    if (response.data.success) {
      // Save evaluation to database
      await axios.post(`/api/projects/${projectId.value}/evaluations`, {
        project_id: projectId.value,
        document_id: selectedDocument.value.id,
        clarity_analysis: response.data.clarity_analysis,
        feasibility_analysis: response.data.feasibility_analysis,
        ai_analysis: response.data.ai_analysis,
        report: response.data.report
      })
      
      await loadEvaluations()
    }
  } catch (err) {
    console.error('Failed to start evaluation:', err)
  } finally {
    evaluating.value = false
  }
}

const handleFileSelect = (event) => {
  file.value = event.target.files[0]
}

const uploadDocument = async () => {
  uploading.value = true
  try {
    let parsedText, filename, content
    
    if (uploadType.value === 'file') {
      if (!file.value) return
      const formData = new FormData()
      formData.append('file', file.value)
      
      const uploadResponse = await axios.post('/api/upload/document', formData)
      parsedText = uploadResponse.data.parsed_text
      filename = file.value.name
      content = uploadResponse.data.text
    } else {
      if (!repoUrl.value) return
      const response = await axios.post('/api/repository/parse', {
        repo_url: repoUrl.value,
        branch: repoBranch.value || 'main'
      })
      parsedText = response.data.combined_text
      filename = repoUrl.value.split('/').pop() || 'repository'
      content = parsedText
    }
    
    const docResponse = await axios.post(`/api/projects/${projectId.value}/documents`, {
      project_id: projectId.value,
      filename: filename,
      content: content,
      parsed_text: parsedText
    })
    
    if (docResponse.data.success) {
      showUploadModal.value = false
      file.value = null
      repoUrl.value = ''
      await loadDocuments()
    }
  } catch (err) {
    console.error('Failed to upload document:', err)
  } finally {
    uploading.value = false
  }
}

const deleteDocument = async (docId) => {
  if (!confirm('Are you sure you want to delete this document?')) return
  try {
    await axios.delete(`/api/projects/documents/${docId}`)
    if (selectedDocument.value?.id === docId) {
      selectedDocument.value = null
      evaluationResults.value = []
    }
    await loadDocuments()
  } catch (err) {
    console.error('Failed to delete document:', err)
  }
}

const viewEvaluation = (evaluation) => {
  currentEvaluation.value = evaluation
  showReportModal.value = true
}

const renderMarkdown = (text) => {
  return marked(text)
}

const downloadReport = (report) => {
  const blob = new Blob([report], { type: 'text/markdown' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `evaluation-report-${new Date().toISOString().split('T')[0]}.md`
  a.click()
  URL.revokeObjectURL(url)
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
}

onMounted(() => {
  loadProject()
  loadDocuments()
})
</script>
