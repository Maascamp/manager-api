import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { ReactQueryDevtools } from '@tanstack/react-query-devtools'
import { Dashboard } from './pages/Dashboard'
import { QueryInterface } from './pages/QueryInterface'
import { Configuration } from './pages/Configuration'
import { Layout } from './components/Layout'
import { useAuthStore } from './stores/authStore'

function App() {
  const { isAuthenticated } = useAuthStore()

  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/query" element={<QueryInterface />} />
          <Route path="/config" element={<Configuration />} />
        </Routes>
      </Layout>
    </Router>
  )
}

export default App
