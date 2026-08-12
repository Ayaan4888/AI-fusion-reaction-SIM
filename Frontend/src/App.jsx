import { Routes, Route } from "react-router-dom";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import CreateSimulation from "./pages/CreateSimulation";
import SimulationHistory from "./pages/SimulationHistory";
import SimulationDetails from "./pages/SimulationDetails";
import Profile from "./pages/Profile";
import NotFound from "./pages/NotFound";
import ProtectedRoute from "./components/ProtectedRoute";

function App() {
  return (
    <Routes>
    <Route path="/" element={<Login />} />
    <Route path="/register" element={<Register />} />

    <Route
        path="/dashboard"
        element={
            <ProtectedRoute>
                <Dashboard />
            </ProtectedRoute>
        }
    />

    <Route
        path="/create-simulation"
        element={
            <ProtectedRoute>
                <CreateSimulation />
            </ProtectedRoute>
        }
    />

    <Route
        path="/history"
        element={
            <ProtectedRoute>
                <SimulationHistory />
            </ProtectedRoute>
        }
    />

    <Route
        path="/simulation/:id"
        element={
            <ProtectedRoute>
                <SimulationDetails />
            </ProtectedRoute>
        }
    />

    <Route
        path="/profile"
        element={
            <ProtectedRoute>
                <Profile />
            </ProtectedRoute>
        }
    />

    <Route path="*" element={<NotFound />} />
</Routes>
  );
}

export default App;