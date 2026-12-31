import { NavLink } from 'react-router'

function Navbar({ user, apilogout, loading }) {
  return (
    <nav className="navbar">
      <h2>ReproTrail</h2>

      <div className="nav-links">
        <NavLink to="/dashboard">
          Dashboard
        </NavLink>

        <NavLink to="/issues">
          My Issues
        </NavLink>
      </div>

      <p>Logged in as {user.username}</p>

      <button
        type="button"
        onClick={apilogout}
        disabled={loading}
      >
        {loading ? 'Logging out...' : 'Logout'}
      </button>
    </nav>
  )
}

export default Navbar