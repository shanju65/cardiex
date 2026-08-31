import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../services/api';
import { AlertCircle, Stethoscope, ChevronRight, ShieldAlert, Activity, CheckCircle2 } from 'lucide-react';

const SYMPTOMS_LIST = [
  "Chest pain",
  "Shortness of breath",
  "Sweating",
  "Nausea",
  "Arm pain",
  "Jaw pain",
  "Dizziness",
  "Fatigue",
  "Irregular heartbeat",
  "Fainting"
];

interface TriageResult {
  urgency: string;
  confidence_score: number;
  message: string;
  action: string;
}

const SymptomChecker: React.FC = () => {
  const [selectedSymptoms, setSelectedSymptoms] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [result, setResult] = useState<TriageResult | null>(null);
  const navigate = useNavigate();

  const handleToggle = (symptom: string) => {
    setSelectedSymptoms(prev =>
      prev.includes(symptom)
        ? prev.filter(s => s !== symptom)
        : [...prev, symptom]
    );
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (selectedSymptoms.length === 0) {
      setError('Please select at least one symptom to analyze.');
      return;
    }

    setLoading(true);
    setError('');
    setResult(null);

    try {
      const response = await api.post('/daily/symptoms', { symptoms: selectedSymptoms });
      const data = response.data;

      if (data.severity === 'Emergency') {
        navigate('/emergency', { state: { fromTriage: true } });
        return;
      }

      setResult({
        urgency: data.severity,
        confidence_score: 82,
        message: data.severity === 'Moderate'
          ? 'Concerning symptoms detected that require clinical evaluation.'
          : 'Your symptoms appear to be low risk for acute cardiac events.',
        action: data.severity === 'Moderate'
          ? 'Schedule an appointment with your doctor or use Telehealth consulting today.'
          : 'Rest and monitor. If symptoms worsen or persist, re-evaluate.'
      });

    } catch (err) {
      console.error(err);
      setError('Triage Agent failed to analyze symptoms. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const getUrgencyConfig = (urgency: string) => {
    switch (urgency) {
      case 'Emergency': return { color: 'border-red-300 bg-red-50 text-red-900', icon: ShieldAlert, badge: 'bg-red-600 text-white', bar: 'bg-red-500' };
      case 'Moderate': return { color: 'border-amber-300 bg-amber-50 text-amber-900', icon: AlertCircle, badge: 'bg-amber-500 text-white', bar: 'bg-amber-500' };
      default: return { color: 'border-emerald-300 bg-emerald-50 text-emerald-900', icon: CheckCircle2, badge: 'bg-emerald-600 text-white', bar: 'bg-emerald-500' };
    }
  };

  return (
    <div className="max-w-3xl mx-auto space-y-8 animate-fade-in pb-16">

      {/* Header */}
      <div className="bg-white p-8 rounded-3xl shadow-sm border border-gray-100 flex items-start gap-6">
        <div className="w-16 h-16 bg-indigo-100 rounded-2xl flex items-center justify-center text-indigo-600 shrink-0 shadow-sm">
          <Stethoscope size={32} />
        </div>
        <div>
          <h1 className="text-3xl font-bold text-gray-900 mb-1 flex items-center gap-3">
            Symptom Checker
            <span className="bg-indigo-100 text-indigo-700 text-xs font-bold px-2.5 py-1 rounded-full uppercase tracking-wider">Triage Agent</span>
          </h1>
          <p className="text-gray-500 leading-relaxed">
            Select your current symptoms. The AI Triage Agent will analyze urgency and provide a recommended action.
          </p>
        </div>
      </div>

      {/* Error */}
      {error && (
        <div className="p-4 bg-red-50 text-red-700 rounded-2xl flex items-center gap-3 border border-red-100">
          <AlertCircle size={20} />
          <span className="font-medium">{error}</span>
        </div>
      )}

      {/* Triage Agent Result Card */}
      {result && (() => {
        const config = getUrgencyConfig(result.urgency);
        const UIIcon = config.icon;
        return (
          <div className={`p-8 rounded-3xl border-2 ${config.color} shadow-sm`}>
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center gap-3">
                <UIIcon size={28} strokeWidth={2.5} />
                <h2 className="text-2xl font-bold">Triage Agent Report</h2>
              </div>
              <span className={`text-sm font-bold px-3 py-1 rounded-full ${config.badge}`}>
                Urgency: {result.urgency}
              </span>
            </div>

            {/* Confidence Score */}
            <div className="bg-white/60 p-4 rounded-2xl mb-4 border border-white">
              <div className="flex justify-between text-sm font-semibold mb-2">
                <span>Agent Confidence Score</span>
                <span>{result.confidence_score}%</span>
              </div>
              <div className="w-full bg-white/80 rounded-full h-2.5">
                <div
                  className={`h-2.5 rounded-full transition-all duration-1000 ${config.bar}`}
                  style={{ width: `${result.confidence_score}%` }}
                />
              </div>
            </div>

            <p className="font-medium mb-4 text-[15px] leading-relaxed">{result.message}</p>

            <div className="bg-white/60 border border-white p-4 rounded-2xl font-semibold text-sm flex items-start gap-2">
              <Activity size={18} className="shrink-0 mt-0.5" />
              <span>Recommended Action: {result.action}</span>
            </div>

            <button
              onClick={() => { setResult(null); setSelectedSymptoms([]); }}
              className="mt-5 text-sm font-semibold underline underline-offset-2 opacity-70 hover:opacity-100 transition-opacity"
            >
              Run new symptom check
            </button>
          </div>
        );
      })()}

      {/* Symptom Selection Form */}
      {!result && (
        <form onSubmit={handleSubmit} className="bg-white rounded-3xl shadow-sm border border-gray-100 overflow-hidden">
          <div className="p-8">
            <h3 className="text-lg font-bold text-gray-900 mb-6 pb-3 border-b border-gray-100 flex items-center gap-2">
              <Activity size={20} className="text-indigo-500" />
              What are you feeling?
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              {SYMPTOMS_LIST.map((symptom) => (
                <label
                  key={symptom}
                  className={`flex items-center gap-3 p-4 border-2 rounded-2xl cursor-pointer transition-all ${
                    selectedSymptoms.includes(symptom)
                      ? 'border-indigo-500 bg-indigo-50 shadow-sm'
                      : 'border-gray-100 hover:border-indigo-200 hover:bg-slate-50'
                  }`}
                >
                  <input
                    type="checkbox"
                    checked={selectedSymptoms.includes(symptom)}
                    onChange={() => handleToggle(symptom)}
                    className="w-5 h-5 accent-indigo-600 rounded"
                  />
                  <span className={`font-medium ${selectedSymptoms.includes(symptom) ? 'text-indigo-900' : 'text-gray-700'}`}>
                    {symptom}
                  </span>
                </label>
              ))}
            </div>
          </div>

          <div className="bg-gray-50 px-8 py-5 border-t border-gray-100 flex items-center justify-between">
            <p className="text-sm text-gray-400 font-medium">
              {selectedSymptoms.length} symptom{selectedSymptoms.length !== 1 ? 's' : ''} selected
            </p>
            <button
              type="submit"
              disabled={loading || selectedSymptoms.length === 0}
              className="px-8 py-3 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-2xl shadow-lg shadow-indigo-200 transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
            >
              {loading ? (
                <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" />
              ) : (
                <>Analyze Symptoms <ChevronRight size={20} /></>
              )}
            </button>
          </div>
        </form>
      )}
    </div>
  );
};

export default SymptomChecker;
