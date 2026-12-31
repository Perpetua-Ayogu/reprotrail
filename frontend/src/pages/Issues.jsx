import { Link, useNavigate } from 'react-router'
import IssueForm from '../components/IssueForm'


function Issues({
  issues,
  loadingIssues,
  handleIssueSubmit,
  handleIssueDelete,
  handleIssueFetch
}) {
  const navigate = useNavigate()


  const submitIssue = async (data) => {
    const newIssue = await handleIssueSubmit(data)

    if (newIssue) {
      navigate(`/issues/${newIssue.id}`)
    }

    return newIssue
  }


  const deleteIssue = async (id) => {
    const confirmed = window.confirm(
      'Are you sure you want to delete this issue?'
    )

    if (confirmed) {
      await handleIssueDelete(id)
    }
  }


  return (
    <div className="page-content">
      <h1>My Issues</h1>

      <section className="auth-card">
        <h2 id="new-issue">Create New Issue</h2>

        <IssueForm
          onSubmit={submitIssue}
          submitLabel="Save Issue"
        />
      </section>

      <section className="auth-card">
        <h2>Saved Issues</h2>

        <button
          type="button"
          onClick={handleIssueFetch}
          disabled={loadingIssues}
        >
          {loadingIssues ? 'Loading...' : 'Refresh Issues'}
        </button>

        {loadingIssues && <p>Loading your issues...</p>}

        {!loadingIssues && issues.length === 0 && (
          <p>You haven't saved any issues yet.</p>
        )}

        <ul className="issue-list">
          {issues.map(issue => (
            <li key={issue.id} className="issue-item">
              <h3>
                <Link to={`/issues/${issue.id}`}>
                  {issue.title}
                </Link>
              </h3>

              <p>{issue.description}</p>
              <p>Status: {issue.status}</p>

              <div className="issue-actions">
                <Link to={`/issues/${issue.id}`}>
                  View Details
                </Link>

                <button
                  type="button"
                  onClick={() => deleteIssue(issue.id)}
                >
                  Delete
                </button>
              </div>
            </li>
          ))}
        </ul>
      </section>
    </div>
  )
}

export default Issues