import { Link } from 'react-router'


function Dashboard({
  user,
  issues,
  loadingIssues,
  handleIssueFetch
}) {
  const resolvedIssues = issues.filter(
    issue => issue.status === 'Resolved'
  )

  const openIssues = issues.filter(
    issue => issue.status === 'Open'
  )


  return (
    <div className="page-content">
      <section className="auth-card">
        <h1>Dashboard</h1>
        <h2>Welcome, {user.username}!</h2>

        <p>Track your bugs, errors, and debugging solutions.</p>

        <div className="dashboard-stats">
          <p>Total Issues: {issues.length}</p>
          <p>Open Issues: {openIssues.length}</p>
          <p>Resolved Issues: {resolvedIssues.length}</p>
        </div>

        <Link to="/issues">
          Create or View Issues
        </Link>
      </section>

      <section className="auth-card">
        <h2>Recent Issues</h2>

        <button
          type="button"
          onClick={handleIssueFetch}
          disabled={loadingIssues}
        >
          {loadingIssues ? 'Loading...' : 'Refresh Issues'}
        </button>

        {!loadingIssues && issues.length === 0 && (
          <p>No issues saved yet.</p>
        )}

        <ul className="issue-list">
          {issues.slice(0, 5).map(issue => (
            <li key={issue.id} className="issue-item">
              <Link to={`/issues/${issue.id}`}>
                {issue.title}
              </Link>

              <p>Status: {issue.status}</p>
            </li>
          ))}
        </ul>
      </section>
    </div>
  )
}

export default Dashboard