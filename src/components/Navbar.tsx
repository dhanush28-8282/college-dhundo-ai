import { Link } from 'react-router-dom';
import './Navbar.css';

const Navbar: React.FC = () => {
  return (
    <header className="cd-navbar">
      <div className="cd-container">
        <div className="logo">College Dhundo <span className="accent">AI</span></div>
        <nav className="navlinks">
          <Link to="/" className="navlink">Home</Link>
          <Link to="/chat" className="navlink">Chat</Link>
          <Link to="/features" className="navlink">Features</Link>
          <Link to="/about" className="navlink">About</Link>
          <Link to="/contact" className="navlink">Contact</Link>
        </nav>
      </div>
    </header>
  );
};

export default Navbar;
