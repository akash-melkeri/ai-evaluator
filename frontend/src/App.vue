<template>
  <div class="min-h-screen bg-gray-100 flex">
    <!-- Sidebar -->
    <aside class="w-64 bg-blue-900 text-white flex flex-col fixed h-full">
      <div class="p-6 border-b border-blue-800">
        <h1 class="text-xl font-bold">AI Project Evaluator</h1>
      </div>
      <nav class="flex-1 p-4">
        <ul class="space-y-2">
          <li>
            <router-link
              to="/"
              class="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-blue-800 transition"
              :class="$route.path === '/' ? 'bg-blue-800' : ''"
            >
              <span>🏠</span>
              <span>Quick Evaluate</span>
            </router-link>
          </li>
          <li>
            <router-link
              to="/projects"
              class="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-blue-800 transition"
              :class="$route.path.startsWith('/projects') ? 'bg-blue-800' : ''"
            >
              <span>📁</span>
              <span>Projects</span>
            </router-link>
          </li>
          <li>
            <router-link
              to="/config"
              class="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-blue-800 transition"
              :class="$route.path === '/config' ? 'bg-blue-800' : ''"
            >
              <span>⚙️</span>
              <span>Configuration</span>
            </router-link>
          </li>
        </ul>
      </nav>
      <div class="p-4 border-t border-blue-800">
        <p class="text-sm text-blue-300">Version 1.0.0</p>
      </div>
    </aside>

    <!-- Main Content -->
    <main class="flex-1 ml-64 p-8">
      <router-view />
    </main>
  </div>
</template>

<script setup>
</script>
