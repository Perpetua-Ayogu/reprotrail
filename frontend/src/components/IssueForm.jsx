import { useState } from 'react'


const emptyIssue = {
  title: '',
  description: '',
  project_name: '',
  programming_language: '',
  error_message: '',
  code_snippet: '',
  status: 'Open',
  final_solution: ''
}


function IssueForm({
  onSubmit,
  initialValues = null,
  submitLabel = 'Save Issue'
}) {
  const [formData, setFormData] = useState(() => {
    const values = {}

    for (const field of Object.keys(emptyIssue)) {
      values[field] = initialValues?.[field] ?? emptyIssue[field]
    }

    return values
  })

  const [saving, setSaving] = useState(false)


  const handleChange = (e) => {
    const { name, value } = e.target

    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }


  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!formData.title.trim()) {
      return
    }

    setSaving(true)

    try {
      const result = await onSubmit(formData)

      if (result && !initialValues) {
        setFormData({ ...emptyIssue })
      }
    } finally {
      setSaving(false)
    }
  }


  return (
    <form className="issue-form" onSubmit={handleSubmit}>
      <input
        className="input-field"
        type="text"
        name="title"
        placeholder="Issue title"
        value={formData.title}
        onChange={handleChange}
        required
      />

      <input
        className="input-field"
        type="text"
        name="project_name"
        placeholder="Project name"
        value={formData.project_name}
        onChange={handleChange}
      />

      <input
        className="input-field"
        type="text"
        name="programming_language"
        placeholder="Programming language"
        value={formData.programming_language}
        onChange={handleChange}
      />

      <textarea
        className="input-field"
        name="description"
        placeholder="Describe the issue"
        value={formData.description}
        onChange={handleChange}
      />

      <textarea
        className="input-field"
        name="error_message"
        placeholder="Paste your error message"
        value={formData.error_message}
        onChange={handleChange}
      />

      <textarea
        className="input-field"
        name="code_snippet"
        placeholder="Paste relevant code"
        value={formData.code_snippet}
        onChange={handleChange}
      />

      <select
        className="input-field"
        name="status"
        value={formData.status}
        onChange={handleChange}
      >
        <option value="Open">Open</option>
        <option value="In Progress">In Progress</option>
        <option value="Resolved">Resolved</option>
      </select>

      <textarea
        className="input-field"
        name="final_solution"
        placeholder="Final solution (optional)"
        value={formData.final_solution}
        onChange={handleChange}
      />

      <button type="submit" disabled={saving}>
        {saving ? 'Saving...' : submitLabel}
      </button>
    </form>
  )
}

export default IssueForm