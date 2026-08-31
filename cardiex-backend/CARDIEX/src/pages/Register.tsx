import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { api } from '../services/api';
import { HeartPulse, AlertCircle, ArrowRight, ArrowLeft } from 'lucide-react';

const Register: React.FC = () => {
  const [step, setStep] = useState(1);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  
  // Step 1: Credentials
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');

  // Step 2: Health Profile
  const [age, setAge] = useState('');
  const [gender, setGender] = useState('Male');
  const [height, setHeight] = useState('');
  const [weight, setWeight] = useState('');
  const [systolicBp, setSystolicBp] = useState('');
  const [diastolicBp, setDiastolicBp] = useState('');
  const [restingHeartRate, setRestingHeartRate] = useState('');
  const [cholesterol, setCholesterol] = useState('');
  const [smoker, setSmoker] = useState(false);
  const [diabetes, setDiabetes] = useState(false);
  const [familyHistory, setFamilyHistory] = useState(false);
  const [physicalActivityLevel, setPhysicalActivityLevel] = useState('medium');
  const [currentMedications, setCurrentMedications] = useState('');

  const navigate = useNavigate();

  const handleNextStep = (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    if (password !== confirmPassword) {
      setError("Passwords do not match");
      return;
    }
    setStep(2);
  };

  const handleRegister = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const userData = {
        full_name: name,
        email,
        password,
      };

      await api.post('/auth/register', userData);
      
      const formData = new URLSearchParams();
      formData.append('username', email);
      formData.append('password', password);

      const loginRes = await api.post('/auth/login', formData, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
      });
      
      const token = loginRes.data.access_token;
      localStorage.setItem('token', token);
      api.defaults.headers.common['Authorization'] = `Bearer ${token}`;

      const profileData = {
        age: parseInt(age) || 0,
        gender,
        height: parseFloat(height) || 0,
        weight: parseFloat(weight) || 0,
        systolic_bp: parseInt(systolicBp) || 0,
        diastolic_bp: parseInt(diastolicBp) || 0,
        resting_heart_rate: parseInt(restingHeartRate) || 0,
        cholesterol: parseInt(cholesterol) || 0,
        smoker,
        diabetes,
        family_history: familyHistory,
        physical_activity_level: physicalActivityLevel,
        current_medications: currentMedications
      };

      await api.post('/health-profile/', profileData);
      
      navigate('/dashboard');
    } catch (err: any) {
      console.error(err);
      if (err?.response?.data?.detail) {
        if (typeof err.response.data.detail === "string") {
            setError(err.response.data.detail);
        } else if (Array.isArray(err.response.data.detail)) {
            setError(err.response.data.detail[0].msg || 'Validation Error');
        } else {
            setError('Registration failed. Please check inputs.');
        }
      } else {
        setError('Registration failed. Server may be down.');
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-xl mx-auto mt-12 bg-white rounded-2xl shadow-xl overflow-hidden border border-slate-100 mb-20">
      <div className="px-8 pt-8 pb-6 bg-gradient-to-br from-rose-50 to-white text-center border-b border-slate-100">
        <div className="w-16 h-16 mx-auto bg-rose-600 rounded-full flex items-center justify-center text-white mb-4 shadow-lg shadow-rose-200">
          <HeartPulse size={32} />
        </div>
        <h2 className="text-2xl font-bold text-slate-800">
          {step === 1 ? 'Join Cardiex' : 'Complete Medical Profile'}
        </h2>
        <p className="text-slate-500 mt-2">
          {step === 1 ? 'Start monitoring your cardiac health today' : 'Accurate data ensures precise risk assessments'}
        </p>
      </div>
      
      <div className="p-8">
        {error && (
          <div className="mb-6 p-4 bg-red-50 text-red-700 rounded-xl flex items-start gap-3 border border-red-100">
            <AlertCircle className="shrink-0 mt-0.5" size={18} />
            <span className="text-sm font-medium leading-tight">{error}</span>
          </div>
        )}
        
        {step === 1 ? (
          <form onSubmit={handleNextStep} className="space-y-5">
            <div>
              <label className="block text-sm font-semibold text-slate-700 mb-2">Full Name *</label>
              <input required type="text" className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-rose-500"
                value={name} onChange={(e) => setName(e.target.value)} />
            </div>
            <div>
              <label className="block text-sm font-semibold text-slate-700 mb-2">Email Address *</label>
              <input required type="email" className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-rose-500"
                value={email} onChange={(e) => setEmail(e.target.value)} />
            </div>
            <div>
              <label className="block text-sm font-semibold text-slate-700 mb-2">Password *</label>
              <input required minLength={6} type="password" className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-rose-500"
                value={password} onChange={(e) => setPassword(e.target.value)} />
            </div>
            <div>
              <label className="block text-sm font-semibold text-slate-700 mb-2">Confirm Password *</label>
              <input required minLength={6} type="password" className="w-full px-4 py-3 bg-slate-50 border border-slate-200 rounded-xl focus:ring-2 focus:ring-rose-500"
                value={confirmPassword} onChange={(e) => setConfirmPassword(e.target.value)} />
            </div>
            <button type="submit" className="w-full py-3 mt-4 bg-rose-600 hover:bg-rose-700 text-white font-bold rounded-xl shadow-lg flex items-center justify-center gap-2">
              <span>Next Step</span><ArrowRight size={20} />
            </button>
            <div className="text-center mt-4 text-sm text-slate-500">
               Already have an account? <Link to="/login" className="font-semibold text-rose-600 hover:text-rose-700">Sign in</Link>
            </div>
          </form>
        ) : (
          <form onSubmit={handleRegister} className="space-y-5">
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Age</label>
                <input required type="number" min="1" max="120" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                  value={age} onChange={(e) => setAge(e.target.value)} />
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Gender</label>
                <select className="w-full px-4 py-3 bg-slate-50 border rounded-xl" value={gender} onChange={(e) => setGender(e.target.value)}>
                  <option>Male</option><option>Female</option><option>Other</option>
                </select>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Height (cm)</label>
                <input required type="number" step="0.1" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                  value={height} onChange={(e) => setHeight(e.target.value)} />
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Weight (kg)</label>
                <input required type="number" step="0.1" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                  value={weight} onChange={(e) => setWeight(e.target.value)} />
              </div>
            </div>

            <div className="grid grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Systolic BP</label>
                <input required type="number" placeholder="120" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                  value={systolicBp} onChange={(e) => setSystolicBp(e.target.value)} />
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Diastolic BP</label>
                <input required type="number" placeholder="80" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                  value={diastolicBp} onChange={(e) => setDiastolicBp(e.target.value)} />
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Resting HR</label>
                <input required type="number" placeholder="72" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                  value={restingHeartRate} onChange={(e) => setRestingHeartRate(e.target.value)} />
              </div>
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-700 mb-2">Cholesterol Level (mg/dL)</label>
              <input required type="number" placeholder="150" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                value={cholesterol} onChange={(e) => setCholesterol(e.target.value)} />
            </div>

            <div className="grid grid-cols-2 gap-4">
              <label className="flex items-center gap-2 cursor-pointer p-3 bg-slate-50 border rounded-xl">
                <input type="checkbox" checked={smoker} onChange={(e) => setSmoker(e.target.checked)} className="w-5 h-5 text-rose-600 rounded" />
                <span className="text-sm font-medium">Smoker</span>
              </label>
              <label className="flex items-center gap-2 cursor-pointer p-3 bg-slate-50 border rounded-xl">
                <input type="checkbox" checked={diabetes} onChange={(e) => setDiabetes(e.target.checked)} className="w-5 h-5 text-rose-600 rounded" />
                <span className="text-sm font-medium">Diabetes</span>
              </label>
              <label className="flex items-center gap-2 cursor-pointer p-3 bg-slate-50 border rounded-xl">
                <input type="checkbox" checked={familyHistory} onChange={(e) => setFamilyHistory(e.target.checked)} className="w-5 h-5 text-rose-600 rounded" />
                <span className="text-sm font-medium">Family History</span>
              </label>
              <div>
                <select className="w-full px-4 py-3 bg-slate-50 border rounded-xl text-sm" value={physicalActivityLevel} onChange={(e) => setPhysicalActivityLevel(e.target.value)}>
                  <option value="low">Low Activity</option>
                  <option value="medium">Medium Activity</option>
                  <option value="high">High Activity</option>
                </select>
              </div>
            </div>

            <div>
              <label className="block text-sm font-semibold text-slate-700 mb-2">Current Medications (optional)</label>
              <input type="text" placeholder="e.g. Lisinopril 10mg" className="w-full px-4 py-3 bg-slate-50 border rounded-xl"
                value={currentMedications} onChange={(e) => setCurrentMedications(e.target.value)} />
            </div>

            <div className="flex gap-4 mt-6">
              <button type="button" onClick={() => setStep(1)} className="w-1/3 py-3 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold rounded-xl flex items-center justify-center gap-2 transition-all">
                <ArrowLeft size={20} /> Back
              </button>
              <button type="submit" disabled={loading} className="w-2/3 py-3 bg-rose-600 hover:bg-rose-700 text-white font-bold rounded-xl shadow-lg flex items-center justify-center gap-2 disabled:opacity-70 transition-all">
                {loading ? <div className="w-6 h-6 border-2 border-white border-t-transparent rounded-full animate-spin" /> : <span>Complete Registration</span>}
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
};

export default Register;
