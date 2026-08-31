import { useState, useEffect } from 'react';
import { api } from '../services/api';

interface TrendData {
  trends: any[];
  data_points: number;
}

const Analytics = () => {
  const [trends, setTrends] = useState<TrendData | null>(null);
  const [anomalies, setAnomalies] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchTrends = async () => {
      try {
        const [trendRes, anomalyRes] = await Promise.all([
          api.get('/intelligence/trends?days=30'),
          api.get('/intelligence/anomalies')
        ]);
        
        setTrends(trendRes.data);
        if (anomalyRes.data.insights_and_alerts) {
           setAnomalies(anomalyRes.data.insights_and_alerts);
        }
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchTrends();
  }, []);

  return (
    <div className="max-w-6xl mx-auto space-y-8 animate-fade-in pb-16">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Health Analytics</h1>
        <p className="text-gray-500 mt-2">AI-driven analysis of your comprehensive cardiovascular profile over the last 30 days.</p>
      </header>

      {loading ? (
        <div className="flex justify-center p-12">
           <div className="w-8 h-8 rounded-full border-4 border-indigo-200 border-t-indigo-600 animate-spin"></div>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          
          <div className="bg-white font-sans p-6 rounded-3xl shadow-sm border border-gray-100 flex flex-col justify-center">
            <h3 className="text-lg font-semibold text-gray-800 mb-2">Data Points Tracked</h3>
            {trends && trends.trends && trends.trends.length > 0 ? (
               <p className="text-3xl font-bold text-teal-600">{trends.data_points}</p>
            ) : (
               <p className="text-gray-400">No recent data registered.</p>
            )}
            <p className="text-sm text-gray-500 mt-2">Days of records historically available for ML models.</p>
          </div>
          
          <div className="bg-white font-sans p-6 rounded-3xl shadow-sm border border-gray-100 flex flex-col justify-center">
            <h3 className="text-lg font-semibold text-gray-800 mb-2">Active Anomalies</h3>
            {anomalies.length > 0 && !anomalies[0].includes("No active") ? (
              <ul className="space-y-2">
                {anomalies.map((alert, idx) => (
                  <li key={idx} className="text-rose-600 font-medium text-sm flex items-start">
                    <span className="mr-2">⚠️</span> {alert}
                  </li>
                ))}
              </ul>
            ) : (
              <p className="text-xl font-medium text-emerald-500 flex items-center">
                <svg className="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
                No abnormalities detected
              </p>
            )}
          </div>

          <div className="md:col-span-2 bg-gradient-to-r from-indigo-50 to-blue-50 p-8 rounded-3xl border border-indigo-100 mt-4">
             <h2 className="text-xl font-bold text-indigo-900 mb-4 flex items-center">
                <svg className="w-6 h-6 text-indigo-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
                Smart Insights
             </h2>
             <p className="text-indigo-800 leading-relaxed text-lg mb-4">
                Cardiex AI has actively analyzed your vital streams and symptom trajectories through the RAG pipeline models. Visit the <strong>Cardio AI assistant</strong> to query exactly how your recent vitals influence your specific long term heart risks.
             </p>
          </div>

        </div>
      )}
    </div>
  );
};

export default Analytics;
