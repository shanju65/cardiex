import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import HealthProfile from './pages/HealthProfile';
import SymptomChecker from './pages/SymptomChecker';
import EmergencyMode from './pages/EmergencyMode';
import CardioAI from './pages/CardioAI';
import Medications from './pages/Medications';
import HealthMetrics from './pages/HealthMetrics';
import Analytics from './pages/Analytics';
import Reports from './pages/Reports';
import Family from './pages/Family';
import AIChat from './pages/AIChat';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-slate-50 font-sans text-slate-900">
        <header className="bg-white shadow-sm sticky top-0 z-10">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 rounded-full bg-rose-600 flex items-center justify-center text-white font-bold">
                C
              </div>
              <span className="font-bold text-xl tracking-tight text-slate-800">Cardiex</span>
            </div>
          </div>
        </header>

        <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <Routes>
            <Route path="/" element={<Navigate to="/login" replace />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/health-profile" element={<HealthProfile />} />
            <Route path="/symptom-checker" element={<SymptomChecker />} />
            <Route path="/emergency" element={<EmergencyMode />} />
            <Route path="/cardio-ai" element={<CardioAI />} />
            <Route path="/medications" element={<Medications />} />
            <Route path="/health-metrics" element={<HealthMetrics />} />
            <Route path="/analytics" element={<Analytics />} />
            <Route path="/reports" element={<Reports />} />
            <Route path="/family" element={<Family />} />
            <Route path="/ai-chat" element={<AIChat />} />
          </Routes>
        </main>
        <AIChat isFloating={true} />
      </div>
    </Router>
  );
}

export default App;
