
import { useEffect, useState } from 'react'
import { Routes, Route, Navigate, useNavigate } from 'react-router'

import Navbar from './components/Navbar'
import Signup from './pages/Signup'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import Issues from './pages/Issues'
import IssueDetails from './pages/IssueDetails'

import './App.css'


async function apiRequest(url, options = {}) {
  const response = await fetch(url, {
    credentials: 'same-origin',
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options.headers
    }
  })

  const contentType = response.headers.get('content-type') || ''

  if (!contentType.includes('application/json')) {
    throw new Error(
      'The server did not return JSON. Check Flask and the Vite proxy.'
    )
  }

  const result = await response.json()

  if (!response.ok) {
    throw new Error(result.error || 'Request failed')
  }

  return result
}


function App() {
  const navigate = useNavigate()

  const [user, setUser] = useState(null)
  const [showSignup, setShowSignup] = useState(true)
  const [issues, setIssues] = useState([])

  const [loading, setLoading] = useState(false)
  const [loadingIssues, setLoadingIssues] = useState(false)
  const [checkingAuth, setCheckingAuth] = useState(true)

  const [error, setError] = useState('')
  const [message, setMessage] = useState('')


  // Check if the user is already logged in
  useEffect(() => {
    let active = true

    apiRequest('/api/me')
      .then(result => {
        if (active) {
          setUser(result.user)
        }
      })
      .catch(() => {
        // No active session
      })
      .finally(() => {
        if (active) {
          setCheckingAuth(false)
        }
      })

    return () => {
      active = false
    }
  }, [])


  // Signup and automatically log in
  const apisignup = async (data) => {
    setLoading(true)
    setError('')
    setMessage('')

    try {
      const result = await apiRequest('/api/signup', {
        method: 'POST',
        body: JSON.stringify(data)
      })

      setUser(result.user)
      setMessage('Welcome to ReproTrail!')

      navigate('/dashboard', { replace: true })
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }


  // Login
  const apilogin = async (data) => {
    setLoading(true)
    setError('')
    setMessage('')

    try {
      const result = await apiRequest('/api/login', {
        method: 'POST',
        body: JSON.stringify(data)
      })

      setUser(result.user)
      setMessage('Login successful.')

      navigate('/dashboard', { replace: true })
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }


  // Logout
  const apilogout = async () => {
    setLoading(true)
    setError('')
    setMessage('')

    try {
      await apiRequest('/api/logout', {
        method: 'POST'
      })

      setUser(null)
      setIssues([])
      setShowSignup(false)
      setMessage('Logged out successfully.')

      navigate('/', { replace: true })
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }


  // Fetch issues automatically after login
  const userId = user?.id

  useEffect(() => {
    if (!userId) {
      setIssues([])
      return
    }

    let active = true

    setIssues([])
    setLoadingIssues(true)

    apiRequest('/api/issues')
      .then(result => {
        if (active) {
          setIssues(result)
        }
      })
      .catch(err => {
        if (active) {
          setError(err.message)
        }
      })
      .finally(() => {
        if (active) {
          setLoadingIssues(false)
        }
      })

    return () => {
      active = false
    }
  }, [userId])


  // GET: Fetch all issues
  const handleIssueFetch = async () => {
    setLoadingIssues(true)
    setError('')

    try {
      const result = await apiRequest('/api/issues')

      setIssues(result)
      return result
    } catch (err) {
      setError(err.message)
      return null
    } finally {
      setLoadingIssues(false)
    }
  }


  // POST: Create a new issue
  const handleIssueSubmit = async (data) => {
    setError('')
    setMessage('')

    try {
      const newIssue = await apiRequest('/api/issues', {
        method: 'POST',
        body: JSON.stringify(data)
      })

      setIssues(prev => [newIssue, ...prev])
      setMessage('Issue saved successfully.')

      return newIssue
    } catch (err) {
      setError(err.message)
      return null
    }
  }


  // PUT: Update an existing issue
  const handleIssueUpdate = async (id, data) => {
    setError('')
    setMessage('')

    try {
      const updatedIssue = await apiRequest(
        `/api/issues/${id}`,
        {
          method: 'PUT',
          body: JSON.stringify(data)
        }
      )

      setIssues(prev =>
        prev.map(issue =>
          issue.id === id ? updatedIssue : issue
        )
      )

      setMessage('Issue updated successfully.')

      return updatedIssue
    } catch (err) {
      setError(err.message)
      return null
    }
  }


  // DELETE: Delete an issue
  const handleIssueDelete = async (id) => {
    setError('')
    setMessage('')

    try {
      await apiRequest(`/api/issues/${id}`, {
        method: 'DELETE'
      })

      setIssues(prev =>
        prev.filter(issue => issue.id !== id)
      )

      setMessage('Issue deleted successfully.')

      return true
    } catch (err) {
      setError(err.message)
      return false
    }
  }


  // Switch between Signup and Login
  const toggleForm = () => {
    setShowSignup(prev => !prev)
    setError('')
    setMessage('')
  }


  if (checkingAuth) {
    return (
      <p className="loading-text">
        Checking login...
      </p>
    )
  }


  return (
    <main className="app-container">
      {user ? (
        <>
          <Navbar
            user={user}
            apilogout={apilogout}
            loading={loading}
          />

          <Routes>
            <Route
              path="/"
              element={
                <Navigate to="/dashboard" replace />
              }
            />

            <Route
              path="/dashboard"
              element={
                <Dashboard
                  user={user}
                  issues={issues}
                  loadingIssues={loadingIssues}
                  handleIssueFetch={handleIssueFetch}
                />
              }
            />

            <Route
              path="/issues"
              element={
                <Issues
                  issues={issues}
                  loadingIssues={loadingIssues}
                  handleIssueSubmit={handleIssueSubmit}
                  handleIssueDelete={handleIssueDelete}
                  handleIssueFetch={handleIssueFetch}
                />
              }
            />

            <Route
              path="/issues/:issueId"
              element={
                <IssueDetails
                  issues={issues}
                  loadingIssues={loadingIssues}
                  handleIssueUpdate={handleIssueUpdate}
                  handleIssueDelete={handleIssueDelete}
                />
              }
            />

            <Route
              path="*"
              element={
                <Navigate to="/dashboard" replace />
              }
            />
          </Routes>
        </>
      ) : (
        <section className="auth-card">
          <h1>ReproTrail</h1>

          {showSignup ? (
            <Signup
              apisignup={apisignup}
              loading={loading}
            />
          ) : (
            <Login
              apilogin={apilogin}
              loading={loading}
            />
          )}

          <button
            type="button"
            className="switch-button"
            onClick={toggleForm}
            disabled={loading}
          >
            {showSignup
              ? 'Already have an account? Login'
              : "Don't have an account? Sign up"}
          </button>
        </section>
      )}

      {error && (
        <p
          className="error-message"
          role="alert"
        >
          {error}
        </p>
      )}

      {message && (
        <p
          className="success-message"
          role="status"
        >
          {message}
        </p>
      )}
    </main>
  )
}

export default App
