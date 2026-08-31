import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../services/api';
import { Activity, ShieldCheck, AlertCircle } from 'lucide-react';

const HealthProfile: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    age: '',
    gender: 'Male',
    height: '',
    weight: '',
    systolic_bp: '',
    diastolic_bp: '',
    cholesterol: '',
    smoker: false,
    diabetes: false,
    family_history: false,
    physical_activity: 'medium',
    resting_heart_rate: '',
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const value = e.target.type === 'checkbox' ? (e.target as HTMLInputElement).checked : e.target.value;
    setFormData({
      ...formData,
      [e.target.name]: value
    });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const payload = {
        age: parseInt(formData.age as string),
        gender: formData.gender,
        height: parseFloat(formData.height as string),
        weight: parseFloat(formData.weight as string),
        systolic_bp: parseInt(formData.systolic_bp as string),
        diastolic_bp: parseInt(formData.diastolic_bp as string),
        cholesterol: parseInt(formData.cholesterol as string),
        smoker: formData.smoker,
        diabetes: formData.diabetes,
        family_history: formData.family_history,
        physical_activity: formData.physical_activity,
        resting_heart_rate: parseInt(formData.resting_heart_rate as string)
      };

      await api.post('/health/assess', payload);
      navigate('/dashboard');
      
    } catch (err) {
      console.error(err);
      if (err instanceof Error) {
        setError(err.message || 'Failed to submit health assessment.');
      } else {
        const axiosErr = err as any; 
        if (axiosErr?.response?.data?.detail) {
           const detail = axiosErr.response.data.detail;
           if (typeof detail === 'string') setError(detail);
           else if (Array.isArray(detail)) setError(detail[0].msg || 'Validation Error');
        } else {
           setError('Failed to submit health assessment.');
        }
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto space-y-8">
      <div className="bg-white p-8 rounded-2xl shadow-sm border border-slate-100 flex items-start gap-6">
        <div className="w-16 h-16 bg-blue-50 rounded-full flex items-center justify-center text-blue-600 shrink-0">
          <Activity size={32} />
        </div>
        <div>
          <h1 className="text-3xl font-bold text-slate-800 mb-2">Health Assessment</h1>
          <p className="text-slate-600">
            Please fill out your clinical indicators below. Our AI engine will analyze these parameters to predict your cardiac risk.
          </p>
        </div>
      </div>

      {error && (
        <div className="p-4 bg-red-50 text-red-700 rounded-xl flex items-center gap-3 border border-red-100">
          <AlertCircle size={20} />
          <span className="font-medium">{error}</span>
        </div>
      )}

      <form onSubmit={handleSubmit} className="bg-white rounded-2xl shadow-sm border border-slate-100 overflow-hidden">
        <div className="p-8 grid grid-cols-1 md:grid-cols-2 gap-8">
          
          <div className="space-y-5">
            <h3 className="text-lg font-semibold text-slate-800 border-b pb-2">Basic Parameters</h3>
            
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Age</label>
                <input required type="number" name="age" value={formData.age} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg" placeholder="Years" />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Gender</label>
                <select name="gender" value={formData.gender} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg">
                  <option value="Male">Male</option>
                  <option value="Female">Female</option>
                  <option value="Other">Other</option>
                </select>
              </div>
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Height (cm)</label>
                <input required type="number" step="0.1" name="height" value={formData.height} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg" placeholder="170" />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Weight (kg)</label>
                <input required type="number" step="0.1" name="weight" value={formData.weight} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg" placeholder="70" />
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium text-slate-700 mb-2">Physical Activity Level</label>
              <select name="physical_activity" value={formData.physical_activity} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg">
                <option value="high">High (Active daily)</option>
                <option value="medium">Medium (Active few days)</option>
                <option value="low">Low (Rarely active)</option>
              </select>
            </div>
          </div>

          <div className="space-y-5">
            <h3 className="text-lg font-semibold text-slate-800 border-b pb-2">Clinical Observations</h3>
            
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Systolic BP</label>
                <input required type="number" name="systolic_bp" value={formData.systolic_bp} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg" placeholder="120" />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Diastolic BP</label>
                <input required type="number" name="diastolic_bp" value={formData.diastolic_bp} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg" placeholder="80" />
              </div>
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Cholesterol</label>
                <input required type="number" name="cholesterol" value={formData.cholesterol} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg" placeholder="mg/dl" />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Resting Heart Rate</label>
                <input required type="number" name="resting_heart_rate" value={formData.resting_heart_rate} onChange={handleChange} className="w-full p-2.5 bg-slate-50 border rounded-lg" placeholder="bpm" />
              </div>
            </div>

            <div className="pt-2 space-y-3">
               <label className="flex items-center gap-3 p-3 bg-slate-50 border rounded-lg cursor-pointer">
                 <input type="checkbox" name="smoker" checked={formData.smoker} onChange={handleChange} className="w-5 h-5 accent-rose-600 rounded" />
                 <span className="text-slate-700 font-medium text-sm">Do you smoke?</span>
               </label>
               
               <label className="flex items-center gap-3 p-3 bg-slate-50 border rounded-lg cursor-pointer">
                 <input type="checkbox" name="diabetes" checked={formData.diabetes} onChange={handleChange} className="w-5 h-5 accent-rose-600 rounded" />
                 <span className="text-slate-700 font-medium text-sm">Do you have diabetes?</span>
               </label>
               
               <label className="flex items-center gap-3 p-3 bg-slate-50 border rounded-lg cursor-pointer">
                 <input type="checkbox" name="family_history" checked={formData.family_history} onChange={handleChange} className="w-5 h-5 accent-rose-600 rounded" />
                 <span className="text-slate-700 font-medium text-sm">Family history of heart disease?</span>
               </label>
            </div>
          </div>
          
        </div>

        <div className="bg-slate-50 p-6 border-t border-slate-100 flex justify-between items-center">
          <div className="text-sm text-slate-500 flex items-center gap-2">
            <ShieldCheck size={18} className="text-green-500" />
            Your data is securely stored and analyzed.
          </div>
          <button
            type="submit"
            disabled={loading}
            className="px-8 py-3 bg-rose-600 hover:bg-rose-700 text-white font-bold rounded-xl shadow-lg shadow-rose-200 transition-all disabled:opacity-70 disabled:cursor-not-allowed flex items-center gap-2"
          >
            {loading ? (
              <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" />
            ) : (
              'Analyze Current Risk'
            )}
          </button>
        </div>
      </form>
    </div>
  );
};

export default HealthProfile;
