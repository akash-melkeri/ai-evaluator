<template>
  <div class="space-y-6">
    <div class="flex justify-between items-center">
      <h1 class="text-3xl font-bold text-gray-900">Projects</h1>
      <button
        @click="showCreateModal = true"
        class="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 font-semibold"
      >
        + New Project
      </button>
    </div>

    <div v-if="loading" class="text-center py-8">
      <p class="text-gray-500">Loading projects...</p>
    </div>

    <div v-else-if="projects.length === 0" class="text-center py-12 bg-white rounded-lg shadow">
      <div class="text-4xl mb-4">📁</div>
      <p class="text-gray-600 mb-4">No projects yet</p>
      <button
        @click="showCreateModal = true"
        class="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700"
      >
        Create your first project
      </button>
    </div>

    <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
      <div
        v-for="project in projects"
        :key="project.id"
        class="bg-white rounded-lg shadow hover:shadow-lg transition-shadow cursor-pointer"
        @click="goToProject(project.id)"
      >
        <div class="p-6">
          <h3 class="text-xl font-semibold text-gray-900 mb-2">{{ project.name }}</h3>
          <p class="text-gray-600 text-sm mb-4 line-clamp-2">{{ project.description || 'No description' }}</p>
          <div class="flex justify-between items-center text-sm text-gray-500">
            <span>Created: {{ formatDate(project.created_at) }}</span>
            <span class="text-blue-600 hover:text-blue-700">View →</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Create Project Modal -->
    <div v-if="showCreateModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white rounded-lg shadow-xl p-6 w-full max-w-md">
        <h2 class="text-2xl font-bold mb-4">Create New Project</h2>
        <div class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Project Name</label>
            <input
              v-model="newProject.name"
              type="text"
              class="w-full border border-gray-300 rounded-lg p-2 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Enter project name"
            />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Description (Optional)</label>
            <textarea
              v-model="newProject.description"
              class="w-full border border-gray-300 rounded-lg p-2 h-24 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Enter project description"
            ></textarea>
          </div>
        </div>
        <div class="flex justify-end space-x-3 mt-6">
          <button
            @click="showCreateModal = false; newProject = { name: '', description: '' }"
            class="px-4 py-2 rounded-lg border border-gray-300 hover:bg-gray-50"
          >
            Cancel
          </button>
          <button
            @click="createProject"
            :disabled="!newProject.name || creating"
            class="px-4 py-2 rounded-lg bg-blue-600 text-white hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            {{ creating ? 'Creating...' : 'Create' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()
const projects = ref([])
const loading = ref(false)
const showCreateModal = ref(false)
const creating = ref(false)
const newProject = ref({ name: '', description: '' })

const loadProjects = async () => {
  loading.value = true
  try {
    const response = await axios.get('/api/projects')
    projects.value = response.data.projects || []
  } catch (err) {
    console.error('Failed to load projects:', err)
  } finally {
    loading.value = false
  }
}

const createProject = async () => {
  creating.value = true
  try {
    const response = await axios.post('/api/projects', newProject.value)
    if (response.data.success) {
      showCreateModal.value = false
      newProject.value = { name: '', description: '' }
      await loadProjects()
    }
  } catch (err) {
    console.error('Failed to create project:', err)
  } finally {
    creating.value = false
  }
}

const goToProject = (projectId) => {
  router.push(`/projects/${projectId}`)
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
}

onMounted(() => {
  loadProjects()
})
</script>
