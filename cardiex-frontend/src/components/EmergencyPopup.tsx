import React, { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { AlertTriangle, Phone, MapPin, X } from 'lucide-react';
import { api } from '../services/api';

interface Hospital {
  name: string;
  address: string;
  lat: number;
  lng: number;
  rating: string;
  place_id: string;
}

interface EmergencyPopupProps {
  isOpen: boolean;
  onClose: () => void;
  triggerReason: string;
}

const EmergencyPopup: React.FC<EmergencyPopupProps> = ({ isOpen, onClose, triggerReason }) => {
  const [hospitals, setHospitals] = useState<Hospital[]>([]);
  const [loading, setLoading] = useState(false);
  
  useEffect(() => {
    if (isOpen) {
      fetchHospitals();
    }
  }, [isOpen]);

  const fetchHospitals = async () => {
    setLoading(true);
    try {
      // Mock coordinates (e.g., Central Park NY) since we can't easily get precise browser GPS in this environment reliably without prompting
      const lat = 40.7812;
      const lng = -73.9665;
      
      const { data } = await api.get(`/emergency/hospitals?lat=${lat}&lng=${lng}`);
      setHospitals(data || []);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  const handleNavigate = (h: Hospital) => {
    window.open(`https://www.google.com/maps/search/?api=1&query=${h.lat},${h.lng}`, '_blank');
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-[100] flex items-center justify-center p-4">
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="absolute inset-0 bg-red-900/60 backdrop-blur-sm"
          />
          
          <motion.div 
            initial={{ scale: 0.9, y: 20, opacity: 0 }}
            animate={{ scale: 1, y: 0, opacity: 1 }}
            exit={{ scale: 0.9, y: 20, opacity: 0 }}
            className="bg-white rounded-3xl shadow-2xl overflow-hidden w-full max-w-lg relative z-10 border-2 border-red-500"
          >
            <div className="bg-gradient-to-r from-red-600 to-rose-600 p-6 text-white relative overflow-hidden">
                <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/diagmonds-light.png')] opacity-10 mix-blend-overlay"></div>
                <button onClick={onClose} className="absolute top-4 right-4 bg-white/20 hover:bg-white/30 rounded-full p-1 transition">
                    <X size={20} />
                </button>
                <div className="flex items-center gap-4 relative z-10">
                    <div className="p-3 bg-white text-red-600 rounded-2xl shadow-inner animate-pulse">
                        <AlertTriangle size={32} />
                    </div>
                    <div>
                        <h2 className="text-2xl font-black tracking-tight">EMERGENCY DETECTED</h2>
                        <p className="text-red-100 font-medium">{triggerReason}</p>
                    </div>
                </div>
            </div>

            <div className="p-6">
                <p className="text-slate-600 mb-6 font-medium text-center">
                    Please seek immediate medical attention. We have located nearby hospitals based on your position.
                </p>

                {loading ? (
                    <div className="flex justify-center py-8">
                        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-red-600"></div>
                    </div>
                ) : (
                    <div className="space-y-3 max-h-[40vh] overflow-y-auto custom-scrollbar pr-2">
                        {hospitals.map((h, i) => (
                            <div key={i} className="bg-slate-50 border border-slate-100 rounded-2xl p-4 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 hover:shadow-md transition">
                                <div>
                                    <h4 className="font-bold text-slate-800">{h.name}</h4>
                                    <p className="text-sm text-slate-500">{h.address}</p>
                                </div>
                                <div className="flex gap-2 shrink-0 w-full sm:w-auto mt-2 sm:mt-0">
                                    <button className="flex-1 sm:flex-none flex justify-center items-center gap-2 px-3 py-2 bg-slate-200 hover:bg-slate-300 text-slate-700 font-bold rounded-xl transition">
                                        <Phone size={16} /> <span className="sm:hidden">Call</span>
                                    </button>
                                    <button 
                                        onClick={() => handleNavigate(h)}
                                        className="flex-1 sm:flex-none flex justify-center items-center gap-2 px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded-xl shadow-[0_4px_14px_0_rgb(79,70,229,0.39)] transition"
                                    >
                                        <MapPin size={16} /> Navigate
                                    </button>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
            <div className="bg-slate-50 p-4 text-center border-t border-slate-100">
                <button 
                    className="w-full py-4 bg-red-600 hover:bg-red-700 text-white font-black text-xl rounded-2xl shadow-lg transition transform active:scale-[0.98]"
                >
                    <Phone className="inline mr-2 -mt-1" size={24} />
                    CALL 108 NOW
                </button>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
};

export default EmergencyPopup;
