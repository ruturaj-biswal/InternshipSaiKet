import { Link } from "react-router-dom";

function Navbar() {
  return (
    <nav className="nav">
      <h2>Saiket App</h2>
      <div>
        <Link to="/">Home</Link>
        <Link to="/login">Login</Link>
        <Link to="/signup">Signup</Link>
      </div>
    </nav>
  );
}

export default Navbar;
