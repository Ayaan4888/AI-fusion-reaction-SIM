import { useNavigate } from "react-router-dom";

export default function Navbar() {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/");
  };

  return (
    <nav className="h-16 bg-slate-800 border-b border-slate-700 flex items-center justify-between px-8">
      <div>
        <h1 className="text-xl font-bold text-cyan-400">
          Nuclear Fusion AI
        </h1>
      </div>

      <button
        onClick={handleLogout}
        className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded-lg transition"
      >
        Logout
      </button>
    </nav>
  );
}