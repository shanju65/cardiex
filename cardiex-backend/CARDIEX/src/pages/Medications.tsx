import React, { useState, useEffect, useRef } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Plus, Upload, Trash2, Clock, AlertCircle, FileText, CheckCircle2 } from 'lucide-react';
import { api } from '../services/api';

interface Medication {
  id: string;
  name: string;
  dosage: string;
  frequency: string;
  time_of_intake: string;
}

const Medications = () => {
  const [medications, setMedications] = useState<Medication[]>([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const fileInputRef = useRef<HTMLInputElement>(null);
  const activeProfileId = localStorage.getItem('active_profile_id') || '';
  
  // Form state
  const [name, setName] = useState('');
  const [dosage, setDosage] = useState('');
  const [frequency, setFrequency] = useState('');
  const [timeOfIntake, setTimeOfIntake] = useState('');

  const fetchMedications = async () => {
    try {
      const endpoint = activeProfileId ? `/medications/list?profile_id=${activeProfileId}` : '/medications/list';
      const response = await api.get(endpoint);
      setMedications(response.data);
      setError('');
    } catch (err: any) {
      setError('Failed to load medications.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchMedications();
  }, [activeProfileId]);

  const handleAddMedication = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(''); setSuccess('');
    try {
      const payload = {
        name,
        dosage,
        frequency,
        time_of_intake: timeOfIntake,
        profile_id: activeProfileId || null
      };
      await api.post('/medications/add', payload);
      setName(''); setDosage(''); setFrequency(''); setTimeOfIntake('');
      setSuccess('Medication added successfully.');
      fetchMedications();
      setTimeout(() => setSuccess(''), 3000);
    } catch (err: any) {
      setError('Failed to add medication.');
    }
  };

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
          // Note: using axios directly or passing it securely depending on api.ts setup
          // We assume api allows multipart requests
          await api.post('/medications/upload', formData, {
              headers: { 'Content-Type': 'multipart/form-data' }
          });
          setSuccess('Prescription analyzed and medications added!');
          fetchMedications();
      } catch (err: any) {
          setError(err.response?.data?.detail || 'Failed to analyze prescription file.');
      } finally {
          setUploading(false);
          if (fileInputRef.current) fileInputRef.current.value = '';
      }
  };

  const handleDelete = async (id: string) => {
    // Note: Assuming a generic DELETE /medications/{id} exists, if not we ignore or mock.
    // The previous code had it so we assume it works.
    try {
      await api.delete(`/medications/${id}`);
      fetchMedications();
    } catch (err: any) {
      setError('Failed to delete medication.');
    }
  };

  return (
    <div className="max-w-6xl mx-auto space-y-8 pb-16 relative">
      <div className="absolute top-0 right-[-100px] w-96 h-96 bg-emerald-400/10 rounded-full blur-[100px] -z-10 pointer-events-none" />

      <header className="bg-white/60 backdrop-blur-xl p-8 rounded-3xl shadow-[0_8px_30px_rgb(0,0,0,0.04)] border border-white/80">
        <h1 className="text-3xl font-black text-slate-800 tracking-tight flex items-center gap-3">
            <div className="p-2 bg-emerald-100 text-emerald-600 rounded-xl"><FileText size={28} /></div>
            Medication Tracker
        </h1>
        <p className="text-slate-500 mt-2 font-medium ml-14">Manage and scan your prescriptions using AI.</p>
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

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        
        {/* Form Column */}
        <div className="space-y-6">
            <motion.div initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }} className="bg-white/80 backdrop-blur-md rounded-3xl p-6 shadow-lg border border-white/60">
            <h2 className="text-lg font-bold mb-4 flex items-center text-slate-800 gap-2">
                <Upload className="text-indigo-500" size={20} /> AI Smart Upload
            </h2>
            <p className="text-sm text-slate-500 mb-4 font-medium">Upload a picture or PDF of your prescription. Our AI will automatically extract the medications.</p>
            
            <input type="file" ref={fileInputRef} onChange={handleFileUpload} className="hidden" accept="image/*,.pdf" />
            
            <button 
                onClick={() => fileInputRef.current?.click()}
                disabled={uploading}
                className="w-full py-4 border-2 border-dashed border-indigo-200 bg-indigo-50 hover:bg-indigo-100 hover:border-indigo-300 text-indigo-700 font-bold rounded-2xl transition-all flex flex-col items-center justify-center gap-2 group"
            >
                {uploading ? (
                    <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600 mb-1"></div>
                ) : (
                    <Upload size={28} className="text-indigo-400 group-hover:text-indigo-600 transition-colors" />
                )}
                {uploading ? "Analyzing Prescription..." : "Tap to Upload Prescription"}
            </button>
            </motion.div>

            <motion.div initial={{ opacity: 0, x: -20 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.1 }} className="bg-white/80 backdrop-blur-md rounded-3xl p-6 shadow-lg border border-white/60">
            <h2 className="text-lg font-bold mb-6 flex items-center text-slate-800 gap-2">
                <Plus className="text-emerald-500" size={20} /> Add Manually
            </h2>
            <form onSubmit={handleAddMedication} className="space-y-4">
                <div>
                <label className="block text-xs font-bold text-slate-400 uppercase tracking-widest mb-2 ml-1">Medication Name</label>
                <input type="text" required value={name} onChange={(e) => setName(e.target.value)} className="w-full px-4 py-3 rounded-2xl bg-slate-50 border border-slate-200 focus:ring-2 focus:ring-emerald-500 focus:bg-white transition-all outline-none font-medium" placeholder="E.g. Aspirin"/>
                </div>
                <div className="grid grid-cols-2 gap-4">
                <div>
                    <label className="block text-xs font-bold text-slate-400 uppercase tracking-widest mb-2 ml-1">Dosage</label>
                    <input type="text" required value={dosage} onChange={(e) => setDosage(e.target.value)} className="w-full px-4 py-3 rounded-2xl bg-slate-50 border border-slate-200 focus:ring-2 focus:ring-emerald-500 focus:bg-white transition-all outline-none font-medium" placeholder="E.g. 50mg"/>
                </div>
                <div>
                    <label className="block text-xs font-bold text-slate-400 uppercase tracking-widest mb-2 ml-1">Frequency</label>
                    <input type="text" required value={frequency} onChange={(e) => setFrequency(e.target.value)} className="w-full px-4 py-3 rounded-2xl bg-slate-50 border border-slate-200 focus:ring-2 focus:ring-emerald-500 focus:bg-white transition-all outline-none font-medium" placeholder="E.g. Daily"/>
                </div>
                </div>
                <div>
                <label className="block text-xs font-bold text-slate-400 uppercase tracking-widest mb-2 ml-1">Time of Intake</label>
                <input type="text" required value={timeOfIntake} onChange={(e) => setTimeOfIntake(e.target.value)} className="w-full px-4 py-3 rounded-2xl bg-slate-50 border border-slate-200 focus:ring-2 focus:ring-emerald-500 focus:bg-white transition-all outline-none font-medium" placeholder="E.g. Morning, with food"/>
                </div>
                <button type="submit" className="w-full mt-2 bg-emerald-600 hover:bg-emerald-700 text-white font-bold py-3.5 rounded-2xl shadow-lg shadow-emerald-200 transition-all active:scale-[0.98]">
                    Save Medication
                </button>
            </form>
            </motion.div>
        </div>

        {/* List Column */}
        <div className="lg:col-span-2">
          {loading ? (
            <div className="flex justify-center p-12">
              <motion.div animate={{ rotate: 360 }} transition={{ repeat: Infinity, duration: 1, ease: "linear" }} className="w-12 h-12 rounded-full border-4 border-emerald-100 border-t-emerald-600"></motion.div>
            </div>
          ) : medications.length === 0 ? (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="bg-white/50 backdrop-blur-sm rounded-3xl p-16 text-center border-2 border-dashed border-slate-200">
              <div className="text-6xl mb-4 opacity-50">💊</div>
              <h3 className="text-xl font-bold text-slate-700 mb-2">No active prescriptions</h3>
              <p className="text-slate-500 font-medium">Upload a prescription or add your medications manually.</p>
            </motion.div>
          ) : (
            <div className="grid gap-4 sm:grid-cols-2">
              {medications.map((med, index) => (
                <motion.div 
                    initial={{ opacity: 0, y: 20 }} 
                    animate={{ opacity: 1, y: 0 }} 
                    transition={{ delay: index * 0.05 }}
                    key={med.id} 
                    className="bg-white/80 backdrop-blur-md rounded-3xl p-6 border border-white/60 shadow-lg hover:shadow-xl hover:-translate-y-1 transition-all relative group"
                >
                    <button 
                        onClick={() => handleDelete(med.id)}
                        className="absolute top-4 right-4 text-slate-300 hover:text-red-500 bg-white/50 hover:bg-red-50 p-2 rounded-xl transition-all opacity-0 group-hover:opacity-100"
                    >
                        <Trash2 size={16} />
                    </button>
                    
                    <div className="w-14 h-14 bg-gradient-to-br from-emerald-100 to-teal-100 text-emerald-600 rounded-2xl flex items-center justify-center mb-4 shadow-inner">
                        <FileText size={24} />
                    </div>
                    
                    <h3 className="text-xl font-black text-slate-800 tracking-tight">{med.name}</h3>
                    
                    <div className="mt-4 space-y-3">
                        <div className="flex justify-between items-center text-sm">
                            <span className="font-bold text-slate-400 uppercase tracking-wider text-xs">Dosage</span>
                            <span className="font-bold text-slate-700">{med.dosage}</span>
                        </div>
                        <div className="flex justify-between items-center text-sm">
                            <span className="font-bold text-slate-400 uppercase tracking-wider text-xs">Frequency</span>
                            <span className="font-bold text-slate-700">{med.frequency}</span>
                        </div>
                        <div className="flex justify-between items-center text-sm">
                            <span className="font-bold text-slate-400 uppercase tracking-wider text-xs flex gap-1"><Clock size={14}/> Time</span>
                            <span className="font-bold text-indigo-600 bg-indigo-50 px-3 py-1 rounded-lg">{med.time_of_intake}</span>
                        </div>
                    </div>
                </motion.div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Medications;
