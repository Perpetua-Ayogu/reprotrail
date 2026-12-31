import { Link, useNavigate, useParams } from 'react-router'
import IssueForm from '../components/IssueForm'


function IssueDetails({
  issues,
  loadingIssues,
  handleIssueUpdate,
  handleIssueDelete
}) {
  const { issueId } = useParams()
  const navigate = useNavigate()

  const issue = issues.find(
    item => String(item.id) === issueId
  )


  if (loadingIssues) {
    return <p>Loading issue details...</p>
  }


  if (!issue) {
    return (
      <div className="auth-card">
        <h2>Issue not found</h2>
        <p>This issue may not exist or may not be available.</p>
        <Link to="/issues">Back to My Issues</Link>
      </div>
    )
  }


  const updateIssue = async (data) => {
    return await handleIssueUpdate(issue.id, data)
  }


  const deleteIssue = async () => {
    const confirmed = window.confirm(
      'Are you sure you want to delete this issue?'
    )

    if (!confirmed) {
      return
    }

    const success = await handleIssueDelete(issue.id)

    if (success) {
      navigate('/issues')
    }
  }


  return (
    <div className="page-content">
      <section className="auth-card">
        <Link to="/issues">Back to My Issues</Link>

        <h1>{issue.title}</h1>

        <p><strong>Status:</strong> {issue.status}</p>

        <p>
          <strong>Project:</strong> {issue.project_name || 'Not specified'}
        </p>

        <p>
          <strong>Language:</strong>{' '}
          {issue.programming_language || 'Not specified'}
        </p>

        <h3>Description</h3>
        <p>{issue.description || 'No description yet.'}</p>

        <h3>Error Message</h3>
        <pre className="code-snippet">
          {issue.error_message || 'No error message saved.'}
        </pre>

        <h3>Code Snippet</h3>
        <pre className="code-snippet">
          {issue.code_snippet || 'No code snippet saved.'}
        </pre>

        <h3>Final Solution</h3>
        <p>{issue.final_solution || 'Not resolved yet.'}</p>
      </section>

      <section className="auth-card">
        <h2>Edit Issue</h2>

        <IssueForm
          key={issue.id}
          initialValues={issue}
          onSubmit={updateIssue}
          submitLabel="Update Issue"
        />

        <button
          type="button"
          className="delete-button"
          onClick={deleteIssue}
        >
          Delete Issue
        </button>
      </section>
    </div>
  )
}

export default IssueDetails