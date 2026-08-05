<template>
  <div class="space-y-6">
    <h1 class="text-3xl font-bold text-gray-900">Agent Configuration</h1>
    <p class="text-gray-600">View and manage AI agent configurations</p>

    <div v-if="agentsConfig" class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-semibold mb-4">Current Agent Configuration</h2>
      <div class="space-y-4">
        <div v-for="(agent, name) in agentsConfig.agents" :key="name" class="border-b pb-4">
          <div class="flex items-center space-x-3">
            <span class="text-2xl">{{ getProviderIcon(agent.provider) }}</span>
            <div>
              <h3 class="font-semibold">{{ formatAgentName(name) }}</h3>
              <p class="text-sm text-gray-600">Provider: {{ agent.provider }} | Model: {{ agent.model }}</p>
              <p class="text-sm text-gray-600">API Key Env: {{ agent.api_key_env }} | Temperature: {{ agent.temperature }}</p>
            </div>
          </div>
        </div>
      </div>
      <button
        @click="loadConfig"
        :disabled="loading"
        class="mt-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
      >
        {{ loading ? 'Loading...' : 'Refresh' }}
      </button>
    </div>

    <div class="bg-blue-50 border-l-4 border-blue-500 p-4">
      <div class="flex">
        <div class="flex-shrink-0">
          <span class="text-2xl">ℹ️</span>
        </div>
        <div class="ml-3">
          <p class="text-sm text-blue-700">
            To change agent configurations, edit the config/agents.yaml file in the backend directory.
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const agentsConfig = ref(null)
const loading = ref(false)

const loadConfig = async () => {
  loading.value = true
  try {
    const response = await axios.get('/api/config/agents')
    agentsConfig.value = response.data
  } catch (err) {
    console.error('Failed to load config:', err)
  } finally {
    loading.value = false
  }
}

const formatAgentName = (name) => {
  return name
    .split('_')
    .map(word => word.charAt(0).toUpperCase() + word.slice(1))
    .join(' ')
}

const getProviderIcon = (provider) => {
  const icons = {
    openai: '🤖',
    gemini: '🧠',
    anthropic: '✨',
    local: '💻',
    custom_api: '🔌'
  }
  return icons[provider] || '❓'
}

onMounted(() => {
  loadConfig()
})
</script>
