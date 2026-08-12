import { NavLink } from "react-router-dom";

export default function Sidebar() {
  const linkClass = ({ isActive }) =>
    `block px-4 py-3 rounded-lg transition ${
      isActive
        ? "bg-cyan-500 text-white"
        : "text-gray-300 hover:bg-slate-700"
    }`;

  return (
    <aside className="w-64 bg-slate-800 min-h-screen border-r border-slate-700 p-6">

      <h2 className="text-2xl font-bold text-cyan-400 mb-10">
        Fusion AI
      </h2>

      <nav className="space-y-2">

        <NavLink to="/dashboard" className={linkClass}>
          Dashboard
        </NavLink>

        <NavLink to="/create-simulation" className={linkClass}>
          Create Simulation
        </NavLink>

        <NavLink to="/history" className={linkClass}>
          Simulation History
        </NavLink>

        <NavLink to="/profile" className={linkClass}>
          Profile
        </NavLink>

      </nav>

    </aside>
  );
}