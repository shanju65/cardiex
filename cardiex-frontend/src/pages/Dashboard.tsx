import React, { useEffect, useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Activity, LogOut, Bell, Heart, Plus, FileText, AlertTriangle, TrendingUp, TrendingDown, Clock, ShieldCheck } from 'lucide-react';
import { api } from '../services/api';
import FamilySwitcher from '../components/FamilySwitcher';
import EmergencyPopup from '../components/EmergencyPopup';

interface HealthData {
  risk_summary: {
     score: number | null;
     level: string;
     last_assessed: string | null;
  };
  health_summary: {
     systolic_bp: number | null;
     diastolic_bp: number | null;
     heart_rate: number | null;
     weight: number | null;
     last_logged: string | null;
  };
  recent_symptoms: {
     severity: string;
     logged_at: string;
  }[];
  recent_alerts?: {
     id: string;
     message: string;
     severity: string;
     type: string;
     created_at: string;
     is_read: boolean;
  }[];
}

const Dashboard: React.FC = () => {
  const [data, setData] = useState<HealthData | null>(null);
  const [loading, setLoading] = useState(true);
  const [alerts, setAlerts] = useState<any[]>([]);
  const [activeProfileId, setActiveProfileId] = useState<string | null>(localStorage.getItem('active_profile_id'));
  const [isEmergencyClosed, setIsEmergencyClosed] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    fetchDashboardData();
  }, [navigate, activeProfileId]);

  const fetchDashboardData = async () => {
    setLoading(true);
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        navigate('/login');
        return;
      }
      
      const endpoint = activeProfileId ? `/dashboard/?profile_id=${activeProfileId}` : '/dashboard/';
      const response = await api.get(endpoint);
      setData(response.data);
      
      if (response.data.recent_alerts) {
         setAlerts(response.data.recent_alerts);
      }
    } catch (err) {
      const axiosErr = err as any;
      if (axiosErr?.response?.status === 401) {
        localStorage.removeItem('token');
        navigate('/login');
      } else if (axiosErr?.response?.status === 404) {
        setData(null);
      }
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('active_profile_id');
    navigate('/login');
  };

  const handleProfileChange = (id: string | null) => {
      setActiveProfileId(id);
  };

  const getRiskGradient = (category: string) => {
    switch (category?.toLowerCase()) {
      case 'high risk': 
      case 'critical risk': return 'from-rose-500 to-red-600 shadow-red-500/30';
      case 'moderate risk':
      case 'medium risk': return 'from-amber-400 to-orange-500 shadow-orange-500/30';
      case 'low risk': return 'from-emerald-400 to-teal-500 shadow-teal-500/30';
      default: return 'from-slate-400 to-slate-500 shadow-slate-500/30';
    }
  };

  const isCriticalAnomaly = alerts.some(a => a.severity?.toLowerCase() === 'high' || a.severity?.toLowerCase() === 'critical');

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <motion.div 
            animate={{ rotate: 360 }}
            transition={{ repeat: Infinity, duration: 1, ease: "linear" }}
            className="rounded-full h-16 w-16 border-4 border-rose-100 border-t-rose-600 shadow-xl"
        />
      </div>
    );
  }

  const containerVariants = {
      hidden: { opacity: 0 },
      show: {
          opacity: 1,
          transition: { staggerChildren: 0.1 }
      }
  };

  const itemVariants: any = {
      hidden: { opacity: 0, y: 20 },
      show: { opacity: 1, y: 0, transition: { type: "spring", stiffness: 300, damping: 24 } }
  };

  return (
    <div className="max-w-6xl mx-auto space-y-8 pb-12 relative">
      <EmergencyPopup 
          isOpen={isCriticalAnomaly && !isEmergencyClosed} 
          onClose={() => setIsEmergencyClosed(true)} 
          triggerReason="Severe cardiac anomaly detected based on your most recent vitals." 
      />
      {/* Decorative Blob */}
      <div className="absolute top-0 right-[-100px] w-96 h-96 bg-rose-400/10 rounded-full blur-[100px] -z-10 pointer-events-none" />
      <div className="absolute bottom-0 left-[-100px] w-96 h-96 bg-blue-400/10 rounded-full blur-[100px] -z-10 pointer-events-none" />

      {/* Header */}
      <motion.div 
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex flex-col md:flex-row justify-between items-start md:items-center bg-white/60 backdrop-blur-xl p-4 md:p-6 rounded-3xl shadow-[0_8px_30px_rgb(0,0,0,0.04)] border border-white/80 gap-4"
      >
        <div className="flex items-center gap-4">
            <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-rose-500 to-indigo-600 flex items-center justify-center text-white shadow-lg rotate-3">
                <Heart size={28} fill="currentColor" />
            </div>
            <div>
            <h1 className="text-2xl md:text-3xl font-black text-slate-800 tracking-tight">
                Nexus Health
            </h1>
            <p className="text-slate-500 text-sm font-medium">Smart Monitoring & Intelligence</p>
            </div>
        </div>
        
        <div className="flex items-center gap-3 md:gap-4 w-full md:w-auto overflow-x-auto pb-2 md:pb-0">
          <FamilySwitcher onProfileChange={handleProfileChange} />
          
          <Link
            to="/symptom-checker"
            className="px-4 py-2.5 bg-slate-800 hover:bg-slate-900 text-white font-bold rounded-full shadow-lg transition-all flex items-center gap-2 text-sm shrink-0"
          >
            <Activity size={16} />
            <span className="hidden md:inline">Log Vitals</span>
          </Link>
          <button 
            onClick={handleLogout}
            className="px-4 py-2.5 bg-white hover:bg-slate-50 text-slate-700 font-bold rounded-full border border-slate-200 shadow-sm transition-all flex items-center gap-2 text-sm shrink-0"
          >
            <LogOut size={16} />
          </button>
        </div>
      </motion.div>

      {!data ? (
        <motion.div 
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            className="bg-white/80 backdrop-blur-md rounded-3xl shadow-xl border border-white p-16 text-center"
        >
          <div className="w-24 h-24 bg-rose-50 rounded-3xl flex items-center justify-center text-rose-500 mx-auto mb-6 rotate-6 shadow-sm border border-rose-100">
            <Activity size={48} />
          </div>
          <h2 className="text-3xl font-black text-slate-800 mb-3 tracking-tight">Welcome to Cardiex</h2>
          <p className="text-slate-500 max-w-md mx-auto mb-8 text-lg">
            Complete your onboarding cardiac flow to activate your intelligent monitor.
          </p>
          <Link
            to="/health-profile"
            className="inline-flex items-center gap-2 px-8 py-4 bg-gradient-to-r from-rose-600 to-rose-500 hover:from-rose-500 hover:to-rose-400 text-white font-bold rounded-2xl shadow-xl shadow-rose-200 transition-all hover:-translate-y-1"
          >
            <FileText size={20} />
            Start Onboarding
          </Link>
        </motion.div>
      ) : (
        <motion.div 
            variants={containerVariants}
            initial="hidden"
            animate="show"
            className="space-y-8"
        >
          {/* A. TOP SECTION (Critical Overview) */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
             <motion.div variants={itemVariants} className={`p-8 rounded-3xl shadow-2xl relative overflow-hidden bg-gradient-to-br ${getRiskGradient(data.risk_summary.level)} text-white`}>
                <div className="absolute top-0 right-0 w-32 h-32 bg-white/10 rounded-full -mr-10 -mt-10 blur-2xl"></div>
                <h3 className="text-sm font-bold uppercase tracking-widest opacity-80 mb-4 flex items-center gap-2">
                    <ShieldCheck size={18} /> Cardiac Risk Score
                </h3>
                <div className="flex items-end gap-3 mb-2">
                    <div className="text-7xl font-black tracking-tighter leading-none">{data.risk_summary.score ?? 'N/A'}</div>
                    <div className="text-xl font-bold opacity-90 mb-1">/ 100</div>
                </div>
                <div className="text-lg font-bold bg-black/20 inline-block px-3 py-1 rounded-lg backdrop-blur-md">
                    {data.risk_summary.level || 'Unknown Level'}
                </div>
             </motion.div>
             
             <motion.div variants={itemVariants} className={`p-8 rounded-3xl shadow-lg border col-span-1 lg:col-span-2 flex flex-col justify-center relative overflow-hidden ${isCriticalAnomaly ? 'bg-gradient-to-r from-red-500 to-rose-600 border-red-400 text-white shadow-red-500/20' : 'bg-white/80 backdrop-blur-md border-white/80 text-slate-800'}`}>
                {isCriticalAnomaly && <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/diagmonds-light.png')] opacity-10 mix-blend-overlay"></div>}
                
                <div className="flex justify-between items-start z-10 w-full">
                    <div>
                    <h3 className={`text-sm font-bold uppercase tracking-widest mb-3 ${isCriticalAnomaly ? 'text-red-100' : 'text-slate-400'}`}>Current Patient Status</h3>
                    <div className="text-4xl font-black flex items-center gap-4 tracking-tight">
                        {isCriticalAnomaly ? (
                        <><AlertTriangle className="text-white animate-pulse" size={40} /> <span className="drop-shadow-sm">Critical Alert Active</span></>
                        ) : (
                        <><Heart className="text-emerald-500 drop-shadow-sm" size={40} fill="currentColor" /> <span>Stable Condition</span></>
                        )}
                    </div>
                    </div>
                    <div className={`text-right ${isCriticalAnomaly ? 'text-red-100' : 'text-slate-500'}`}>
                    <div className="text-xs font-bold uppercase tracking-wider mb-1 flex items-center gap-1 justify-end"><Clock size={12}/> Last Assessed</div>
                    <div className="font-semibold">
                        {data.risk_summary.last_assessed ? new Date(data.risk_summary.last_assessed).toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'}) : 'N/A'}
                    </div>
                    </div>
                </div>
             </motion.div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            <div className="lg:col-span-2 space-y-8">
              
              {/* B. REAL-TIME ANOMALY PANEL */}
              <motion.div variants={itemVariants} className="bg-white/70 backdrop-blur-xl rounded-3xl shadow-lg border border-white/60 p-8">
                 <div className="flex justify-between items-center mb-6">
                     <h2 className="text-xl font-black text-slate-800 flex items-center gap-3 tracking-tight">
                        <div className="p-2 bg-rose-100 text-rose-600 rounded-xl"><Activity size={20} /></div>
                        Vitals Monitor
                     </h2>
                 </div>

                 {isCriticalAnomaly && (
                    <motion.div 
                        initial={{ opacity: 0, scale: 0.95 }}
                        animate={{ opacity: 1, scale: 1 }}
                        className="mb-8 bg-gradient-to-r from-red-600 to-rose-600 text-white p-5 rounded-2xl shadow-xl border border-red-500/50 flex items-start gap-4 relative overflow-hidden"
                    >
                        <div className="absolute inset-0 bg-white/10 animate-pulse rounded-2xl" />
                        <AlertTriangle size={32} className="shrink-0 mt-0.5" />
                        <div className="z-10">
                            <h3 className="font-black text-xl leading-tight tracking-tight">EMERGENCY PROTOCOL TRIGGERED</h3>
                            <p className="text-red-100 font-medium mt-1">Abnormalities detected. Proceed to Emergency tab or call 911.</p>
                        </div>
                    </motion.div>
                 )}
                 <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div className="bg-white p-6 rounded-2xl border border-slate-100 shadow-[0_2px_10px_rgb(0,0,0,0.02)] hover:shadow-[0_8px_30px_rgb(0,0,0,0.04)] transition-all">
                       <div className="text-xs font-bold text-slate-400 uppercase tracking-widest mb-2">Blood Pressure</div>
                       <div className="text-4xl font-black text-slate-800 flex items-center justify-between tracking-tighter">
                         {data.health_summary.systolic_bp ? `${data.health_summary.systolic_bp}/${data.health_summary.diastolic_bp}` : '--'}
                         {(data.health_summary.systolic_bp || 0) > 130 ? <TrendingUp className="text-rose-500 bg-rose-50 p-2 rounded-xl" size={40} /> : <TrendingDown className="text-emerald-500 bg-emerald-50 p-2 rounded-xl" size={40} />}
                       </div>
                    </div>
                    <div className="bg-white p-6 rounded-2xl border border-slate-100 shadow-[0_2px_10px_rgb(0,0,0,0.02)] hover:shadow-[0_8px_30px_rgb(0,0,0,0.04)] transition-all">
                       <div className="text-xs font-bold text-slate-400 uppercase tracking-widest mb-2">Heart Rate</div>
                       <div className="text-4xl font-black text-slate-800 flex items-center justify-between tracking-tighter">
                         {data.health_summary.heart_rate ? `${data.health_summary.heart_rate}` : '--'} <span className="text-xl text-slate-400 ml-1 font-bold">bpm</span>
                         {(data.health_summary.heart_rate || 0) > 100 ? <TrendingUp className="text-rose-500 bg-rose-50 p-2 rounded-xl" size={40} /> : <TrendingDown className="text-emerald-500 bg-emerald-50 p-2 rounded-xl" size={40} />}
                       </div>
                    </div>
                 </div>
              </motion.div>

              {/* E. HEALTH INTELLIGENCE MODULES */}
              <motion.div variants={itemVariants}>
                <h2 className="text-xl font-black text-slate-800 mb-6 flex items-center gap-3 tracking-tight">
                  <div className="p-2 bg-indigo-100 text-indigo-600 rounded-xl"><Plus size={20} /></div>
                  Health Modules
                </h2>
                <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
                  <ModuleCard to="/health-metrics" icon="📊" title="Metrics" color="blue" />
                  <ModuleCard to="/medications" icon="💊" title="Medications" color="emerald" />
                  <ModuleCard to="/reports" icon="📋" title="Lab Reports" color="indigo" />
                  <ModuleCard to="/emergency" icon="🚑" title="Emergency" color="rose" />
                </div>
              </motion.div>

            </div>
            
            <div className="space-y-8">
              {/* D. ALERTS PANEL */}
              <motion.div variants={itemVariants} className="bg-white/70 backdrop-blur-xl rounded-3xl shadow-lg border border-white/60 p-6 flex flex-col h-full min-h-[500px]">
                <h2 className="text-xl font-black text-slate-800 flex items-center gap-3 tracking-tight mb-6">
                  <div className="p-2 bg-amber-100 text-amber-600 rounded-xl"><Bell size={20} /></div>
                  Intelligence
                </h2>
                <div className="space-y-4 flex-1 overflow-y-auto pr-2 custom-scrollbar">
                  {alerts.length > 0 ? (
                    alerts.map((alert, idx) => (
                      <div key={idx} className={`p-4 rounded-2xl border-2 transition-all hover:scale-[1.02] ${alert.severity?.toLowerCase() === 'high' || alert.severity?.toLowerCase() === 'critical' ? 'bg-white border-rose-200 shadow-sm' : 'bg-white border-amber-200 shadow-sm'}`}>
                         <h4 className={`font-black text-sm uppercase tracking-wide mb-1 ${alert.severity?.toLowerCase() === 'high' || alert.severity?.toLowerCase() === 'critical' ? 'text-rose-600' : 'text-amber-600'}`}>
                            {alert.type}
                         </h4>
                         <p className="text-sm font-semibold text-slate-700 leading-snug">{alert.message}</p>
                      </div>
                    ))
                  ) : (
                    <div className="flex flex-col items-center justify-center p-8 h-48 bg-slate-50/50 rounded-2xl border border-slate-100 border-dashed">
                        <ShieldCheck size={32} className="text-emerald-400 mb-2" />
                        <p className="text-slate-500 font-bold text-sm text-center">No recent alerts.<br/>Systems normal.</p>
                    </div>
                  )}
                  
                  {data.recent_symptoms && data.recent_symptoms.length > 0 && (
                    <div className="mt-6 pt-6 border-t border-slate-100">
                      <h4 className="text-xs font-bold text-slate-400 mb-4 uppercase tracking-widest pl-1">Recent Logs</h4>
                      {data.recent_symptoms.map((sym, idx) => (
                        <div key={`sym-${idx}`} className={`mb-3 p-4 rounded-2xl border-2 text-sm flex justify-between items-center bg-white ${sym.severity === 'Emergency' ? 'border-rose-100' : 'border-slate-100'}`}>
                           <span className={`font-bold ${sym.severity === 'Emergency' ? 'text-rose-600' : 'text-slate-700'}`}>{sym.severity} Report</span>
                           <span className="font-medium text-slate-400 text-xs bg-slate-50 px-2 py-1 rounded-md">{new Date(sym.logged_at).toLocaleDateString()}</span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              </motion.div>
            </div>
          </div>
          
        </motion.div>
      )}
    </div>
  );
};

const ModuleCard = ({ to, icon, title, color }: { to: string, icon: string, title: string, color: string }) => {
    return (
        <Link to={to} className={`group bg-white/80 backdrop-blur-md p-6 rounded-3xl shadow-sm border-2 border-transparent hover:border-${color}-200 hover:shadow-xl hover:shadow-${color}-500/10 transition-all duration-300 hover:-translate-y-1 text-center flex flex-col items-center justify-center gap-3`}>
            <div className={`text-4xl p-4 bg-${color}-50 rounded-2xl group-hover:scale-110 group-hover:bg-${color}-100 transition-all duration-300`}>{icon}</div>
            <h3 className="font-bold text-slate-700">{title}</h3>
        </Link>
    );
};

export default Dashboard;
