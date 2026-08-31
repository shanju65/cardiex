import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Upload, FileText, AlertCircle, CheckCircle2 } from 'lucide-react';
import { api } from '../services/api';

interface MedicalReport {
  id: string;
  file_name: string;
  extracted_data: Record<string, any>;
  abnormalities: string[];
  summary: string;
  created_at: string;
}

const Reports = () => {
  const [reports, setReports] = useState<MedicalReport[]>([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const fileInputRef = useRef<HTMLInputElement>(null);
  const activeProfileId = localStorage.getItem('active_profile_id') || '';

  const fetchReports = async () => {
    try {
      const endpoint = activeProfileId ? `/reports/analyze?profile_id=${activeProfileId}` : '/reports/analyze';
      const response = await api.get(endpoint);
      setReports(response.data);
      setError('');
    } catch (err: any) {
      setError('Failed to load reports.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchReports();
  }, [activeProfileId]);

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
      const file = e.target.files?.[0];
      if (!file) return;

      setError(''); setSuccess('');
      setUploading(true);
      
      const formData = new FormData();
      formData.append('file', file);
      if (activeProfileId) {
          formData.append('profile_id', activeProfileId);
      }

      try {
          await api.post('/reports/upload', formData, {
              headers: { 'Content-Type': 'multipart/form-data' }
          });
          setSuccess('Report analyzed successfully!');
          fetchReports();
      } catch (err: any) {
          setError(err.response?.data?.detail || 'Failed to analyze report file.');
      } finally {
          setUploading(false);
          if (fileInputRef.current) fileInputRef.current.value = '';
      }
  };

  return (
    <div className="max-w-6xl mx-auto space-y-8 pb-16 relative">
      <div className="absolute top-0 right-[-100px] w-96 h-96 bg-indigo-400/10 rounded-full blur-[100px] -z-10 pointer-events-none" />

      <header className="bg-white/60 backdrop-blur-xl p-8 rounded-3xl shadow-[0_8px_30px_rgb(0,0,0,0.04)] border border-white/80 flex flex-col md:flex-row justify-between md:items-center gap-4">
        <div>
            <h1 className="text-3xl font-black text-slate-800 tracking-tight flex items-center gap-3">
                <div className="p-2 bg-indigo-100 text-indigo-600 rounded-xl"><FileText size={28} /></div>
                Doctor Reports
            </h1>
            <p className="text-slate-500 mt-2 font-medium ml-14">AI-powered medical document analysis.</p>
        </div>
        
        <input type="file" ref={fileInputRef} onChange={handleFileUpload} className="hidden" accept="image/*,.pdf" />
        <button 
            onClick={() => fileInputRef.current?.click()}
            disabled={uploading}
            className="px-6 py-4 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-2xl shadow-xl shadow-indigo-200 transition-all flex items-center justify-center gap-3 active:scale-[0.98]"
        >
            {uploading ? (
                <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
            ) : (
                <Upload size={20} />
            )}
            {uploading ? "Analyzing with AI..." : "Upload Report"}
        </button>
      </header>

      <AnimatePresence>
        {error && (
            <motion.div initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }} className="bg-red-50 text-red-600 p-4 rounded-2xl border border-red-100 flex items-center font-medium">
                <AlertCircle className="w-5 h-5 mr-3" /> {error}
            </motion.div>
        )}
        {success && (
            <motion.div initial={{ opacity: 0, y: -10 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }} className="bg-emerald-50 text-emerald-600 p-4 rounded-2xl border border-emerald-100 flex items-center font-medium">
                <CheckCircle2 className="w-5 h-5 mr-3" /> {success}
            </motion.div>
        )}
      </AnimatePresence>

      <div className="w-full">
          {loading ? (
            <div className="flex justify-center p-12">
              <motion.div animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 1, ease: "linear" }} className="w-12 h-12 rounded-full border-4 border-indigo-100 border-t-indigo-600"></motion.div>
            </div>
          ) : reports.length === 0 ? (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="bg-white/50 backdrop-blur-sm rounded-3xl p-16 text-center border-2 border-dashed border-slate-200 max-w-2xl mx-auto mt-12">
              <div className="text-6xl mb-4 opacity-50">📑</div>
              <h3 className="text-xl font-bold text-slate-700 mb-2">No reports analyzed yet</h3>
              <p className="text-slate-500 font-medium leading-relaxed">Upload your recent lab results, doctor's notes, or discharge summaries. Our Gemini AI model will automatically extract vital signs and detect clinical abnormalities.</p>
            </motion.div>
          ) : (
            <div className="grid gap-6">
              {reports.map((r, index) => (
                <motion.div 
                    initial={{ opacity: 0, y: 20 }} 
                    animate={{ opacity: 1, y: 0 }} 
                    transition={{ delay: index * 0.1 }}
                    key={r.id} 
                    className="bg-white/80 backdrop-blur-md rounded-3xl p-8 border border-white/60 shadow-lg"
                >
                   <div className="flex justify-between items-start mb-6">
                       <div>
                           <h3 className="text-2xl font-black text-slate-800 tracking-tight">{r.file_name}</h3>
                           <p className="text-slate-400 font-semibold text-sm mt-1">{new Date(r.created_at).toLocaleString()}</p>
                       </div>
                       <div className="bg-indigo-50 text-indigo-600 font-bold px-4 py-2 rounded-xl text-sm border border-indigo-100">
                           AI Analyzed
                       </div>
                   </div>

                   <p className="text-slate-700 text-lg leading-relaxed font-medium mb-8 bg-slate-50/50 p-6 rounded-2xl border border-slate-100">
                       "{r.summary}"
                   </p>

                   <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                       <div>
                           <h4 className="font-bold text-xs uppercase tracking-widest text-slate-400 mb-4 flex items-center gap-2"><FileText size={14}/> Extracted Vitals</h4>
                           {r.extracted_data && Object.keys(r.extracted_data).length > 0 ? (
                               <div className="grid grid-cols-2 gap-3">
                                   {Object.entries(r.extracted_data).map(([key, value]) => (
                                       <div key={key} className="bg-white p-4 rounded-2xl border border-slate-100 shadow-sm flex flex-col justify-center">
                                           <span className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">{key.replace('_', ' ')}</span>
                                           <span className="text-xl font-black text-slate-800">{String(value)}</span>
                                       </div>
                                   ))}
                               </div>
                           ) : (
                               <p className="text-slate-500 italic text-sm">No structured data extracted.</p>
                           )}
                       </div>

                       <div>
                            <h4 className="font-bold text-xs uppercase tracking-widest text-slate-400 mb-4 flex items-center gap-2"><AlertCircle size={14}/> Detected Abnormalities</h4>
                            {r.abnormalities && r.abnormalities.length > 0 ? (
                                <ul className="space-y-3">
                                    {r.abnormalities.map((ab, i) => (
                                        <li key={i} className="flex items-start gap-3 bg-rose-50 p-4 rounded-2xl border border-rose-100">
                                            <AlertCircle size={18} className="text-rose-500 shrink-0 mt-0.5" />
                                            <span className="font-bold text-rose-800 leading-tight">{ab}</span>
                                        </li>
                                    ))}
                                </ul>
                            ) : (
                                <div className="bg-emerald-50 p-4 rounded-2xl border border-emerald-100 flex items-center gap-3">
                                    <CheckCircle2 className="text-emerald-500" size={20} />
                                    <span className="font-bold text-emerald-800">No major abnormalities detected by AI.</span>
                                </div>
                            )}
                       </div>
                   </div>
                </motion.div>
              ))}
            </div>
          )}
      </div>
    </div>
  );
};

export default Reports;
