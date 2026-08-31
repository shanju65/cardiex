import React, { useState, useEffect } from 'react';
import { api } from '../services/api';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

interface TrendData {
  date: string;
  systolic_bp: number | null;
  diastolic_bp: number | null;
  heart_rate: number | null;
  weight: number | null;
}

const HealthMetrics = () => {
  const [trends, setTrends] = useState<TrendData[]>([]);
  const [loading, setLoading] = useState(true);
  
  // Form State
  const [metricType, setMetricType] = useState('blood_pressure');
  const [value, setValue] = useState('');
  const [unit, setUnit] = useState('mmHg');

  const fetchMetrics = async () => {
    try {
      const response = await api.get('/intelligence/trends?days=30');
      if (response.data.trends) {
         setTrends(response.data.trends);
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchMetrics();
  }, []);

  const handleAddMetric = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      let payload: any = {};
      
      if (metricType === 'blood_pressure') {
        const [sys, dia] = value.split('/');
        payload.systolic_bp = parseInt(sys);
        payload.diastolic_bp = parseInt(dia);
      } else if (metricType === 'heart_rate') {
        payload.heart_rate = parseInt(value);
      } else if (metricType === 'weight') {
        payload.weight = parseFloat(value);
      }
      
      await api.post('/daily/health', payload);
      setValue('');
      fetchMetrics();
    } catch (err) {
      console.error(err);
    }
  };

  // Process data for charts
  const bpData = trends.filter(t => t.systolic_bp !== null).map(t => ({
      date: new Date(t.date).toLocaleDateString(),
      Systolic: t.systolic_bp || 0,
      Diastolic: t.diastolic_bp || 0,
  }));

  return (
    <div className="max-w-6xl mx-auto space-y-8 animate-fade-in pb-16">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Health Metrics</h1>
        <p className="text-gray-500 mt-2">Log and track your daily cardiac and biometric health data.</p>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        
        {/* Form */}
        <div className="lg:col-span-1 bg-white rounded-3xl p-6 shadow-sm border border-gray-100 h-fit">
          <h2 className="text-xl font-semibold mb-6 flex items-center text-gray-800">Log New Metric</h2>
          <form onSubmit={handleAddMetric} className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Type</label>
              <select 
                value={metricType} 
                onChange={(e) => {
                  setMetricType(e.target.value);
                  if (e.target.value === 'blood_pressure') setUnit('mmHg');
                  if (e.target.value === 'heart_rate') setUnit('bpm');
                  if (e.target.value === 'weight') setUnit('kg');
                }}
                className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none"
              >
                <option value="blood_pressure">Blood Pressure (Systolic/Diastolic)</option>
                <option value="heart_rate">Heart Rate</option>
                <option value="weight">Weight</option>
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Value</label>
              <div className="flex gap-2">
                <input 
                  type="text" 
                  value={value} 
                  onChange={(e) => setValue(e.target.value)} 
                  required 
                  placeholder={metricType === 'blood_pressure' ? '120/80' : 'e.g. 75'}
                  className="flex-1 px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none"
                />
                <input 
                  type="text" 
                  value={unit} 
                  disabled 
                  className="w-24 bg-gray-50 px-4 py-3 rounded-xl border border-gray-200 text-gray-500"
                />
              </div>
            </div>
            <button type="submit" className="w-full mt-6 bg-indigo-600 hover:bg-indigo-700 text-white font-medium py-3 rounded-xl transition-colors shadow-sm shadow-indigo-200">
              Save Reading
            </button>
          </form>
        </div>

        {/* Charts & History */}
        <div className="lg:col-span-2 space-y-8">
          
          <div className="bg-white rounded-3xl p-6 shadow-sm border border-gray-100">
            <h2 className="text-xl font-semibold mb-6 text-gray-800">Blood Pressure Trends</h2>
            <div className="h-72 w-full">
              {bpData.length > 0 ? (
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={bpData} margin={{ top: 5, right: 20, bottom: 5, left: 0 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
                    <XAxis dataKey="date" stroke="#9ca3af" fontSize={12} tickMargin={10} />
                    <YAxis stroke="#9ca3af" fontSize={12} />
                    <Tooltip contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }} />
                    <Legend wrapperStyle={{ paddingTop: '20px' }} />
                    <Line type="monotone" dataKey="Systolic" stroke="#ef4444" strokeWidth={3} dot={{ r: 4 }} activeDot={{ r: 6 }} />
                    <Line type="monotone" dataKey="Diastolic" stroke="#6366f1" strokeWidth={3} dot={{ r: 4 }} activeDot={{ r: 6 }} />
                  </LineChart>
                </ResponsiveContainer>
              ) : (
                <div className="h-full flex items-center justify-center text-gray-400">Not enough data to graph</div>
              )}
            </div>
          </div>

          <div className="bg-white rounded-3xl p-6 shadow-sm border border-gray-100">
            <h2 className="text-xl font-semibold mb-4 text-gray-800">Recent Logs Summary</h2>
            {loading ? (
                <div className="animate-pulse flex space-x-4"><div className="flex-1 space-y-4 py-1"><div className="h-4 bg-gray-200 rounded w-3/4"></div><div className="h-4 bg-gray-200 rounded"></div></div></div>
            ) : (
                <div className="divide-y divide-gray-100">
                  {trends.slice().reverse().slice(0, 5).map((t, idx) => (
                    <div key={idx} className="py-4 flex flex-col justify-between items-start gap-2 sm:flex-row sm:items-center">
                      <div>
                        <p className="font-medium text-gray-900">Daily Health Profile</p>
                        <p className="text-sm text-gray-500">{new Date(t.date).toLocaleString()}</p>
                      </div>
                      <div className="flex gap-2 flex-wrap">
                        {t.systolic_bp && (
                          <span className="font-bold text-sm text-rose-600 bg-rose-50 px-3 py-1 rounded-lg">
                            BP: {t.systolic_bp}/{t.diastolic_bp} mmHg
                          </span>
                        )}
                        {t.heart_rate && (
                          <span className="font-bold text-sm text-indigo-600 bg-indigo-50 px-3 py-1 rounded-lg">
                            HR: {t.heart_rate} bpm
                          </span>
                        )}
                        {t.weight && (
                          <span className="font-bold text-sm text-emerald-600 bg-emerald-50 px-3 py-1 rounded-lg">
                            Wt: {t.weight} kg
                          </span>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
            )}
          </div>

        </div>
      </div>
    </div>
  );
};

export default HealthMetrics;
