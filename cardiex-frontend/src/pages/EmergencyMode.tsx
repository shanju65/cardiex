import React, { useEffect, useState } from 'react';
import { useLocation, Link } from 'react-router-dom';
import { AlertOctagon, PhoneCall, ChevronLeft } from 'lucide-react';
import HospitalMap from '../components/HospitalMap';
import { api } from '../services/api';

const EmergencyMode: React.FC = () => {
  const location = useLocation();
  const analysisResult = location.state?.result;
  const [triggerStatus, setTriggerStatus] = useState<any>(null);

  useEffect(() => {
    // Notify the backend that the user is entering emergency mode
    if (analysisResult?.urgency_level === 'Emergency') {
      api.post('/emergency/trigger').then(res => setTriggerStatus(res.data)).catch(console.error);
    } else {
      // Manual trigger from dashboard, fetch hospitals via backend since we don't have an emergency payload
      navigator.geolocation.getCurrentPosition(
        (pos) => {
            api.get(`/emergency/hospitals?lat=${pos.coords.latitude}&lng=${pos.coords.longitude}`)
               .then(res => setTriggerStatus({ status: 'Manual Override Active', instructions: 'Drive to the nearest facility below.', nearby_hospitals: res.data }))
               .catch(console.error);
        },
        () => {
            // Default coords if blocked
            api.get(`/emergency/hospitals?lat=40.7128&lng=-74.0060`)
               .then(res => setTriggerStatus({ status: 'Manual Override Active', instructions: 'Location blocked. Showing default facilities.', nearby_hospitals: res.data }))
               .catch(console.error);
        }
      );
    }
  }, [analysisResult]);


  return (
    <div className="max-w-5xl mx-auto">
      {/* Critical Alert Header */}
      <div className="bg-red-600 text-white p-8 rounded-t-3xl shadow-xl flex flex-col md:flex-row items-center justify-between gap-6 relative overflow-hidden">
        {/* Animated background pulse */}
        <div className="absolute inset-0 bg-red-500 animate-pulse opacity-20"></div>
        
        <div className="relative z-10 flex items-center gap-6">
          <div className="w-20 h-20 bg-white/20 rounded-full flex items-center justify-center shrink-0 backdrop-blur-sm">
            <AlertOctagon size={48} className="text-white" />
          </div>
          <div>
            <div className="inline-block px-3 py-1 bg-black/20 rounded-full text-xs font-extrabold tracking-widest uppercase mb-2">
              {analysisResult ? 'Critical Urgency Detected' : 'Emergency Facilities Map'}
            </div>
            <h1 className="text-4xl font-black mb-2">
              {analysisResult ? 'Seek Medical Attention' : 'Nearby Cardiac Hospitals'}
            </h1>
            <p className="text-red-100 text-lg max-w-xl">
              {analysisResult?.analysis_result?.message || 'Showing nearest emergency cardiac facilities based on your geographic location.'}
            </p>
          </div>
        </div>

        <button className="relative z-10 w-full md:w-auto px-8 py-4 bg-white text-red-600 font-black rounded-2xl shadow-xl hover:-translate-y-1 hover:shadow-2xl hover:bg-red-50 transition-all flex items-center justify-center gap-3 text-xl">
          <PhoneCall size={28} />
          Call 108 Now
        </button>
      </div>

      <div className="bg-white rounded-b-3xl shadow-lg border-x border-b border-slate-100 p-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-12">
          
          {/* Action Panel */}
          <div className="lg:col-span-1 space-y-8">
            <div>
              <h3 className="text-xl font-bold text-slate-800 mb-4 border-b pb-2">Immediate Instructions</h3>
              <ul className="space-y-4">
                <li className="flex gap-4 items-start">
                  <div className="w-8 h-8 rounded-full bg-red-100 text-red-600 font-bold flex items-center justify-center shrink-0">1</div>
                  <p className="text-slate-700 font-medium pt-1">Stop all physical activity and rest immediately.</p>
                </li>
                <li className="flex gap-4 items-start">
                  <div className="w-8 h-8 rounded-full bg-red-100 text-red-600 font-bold flex items-center justify-center shrink-0">2</div>
                  <p className="text-slate-700 font-medium pt-1">Have someone else call emergency services or drive you to a hospital.</p>
                </li>
                <li className="flex gap-4 items-start">
                  <div className="w-8 h-8 rounded-full bg-red-100 text-red-600 font-bold flex items-center justify-center shrink-0">3</div>
                  <p className="text-slate-700 font-medium pt-1">Chew and swallow aspirin if recommended by a doctor.</p>
                </li>
              </ul>
            </div>

            <div className="bg-slate-50 p-6 rounded-2xl border border-slate-100">
               <h4 className="font-bold text-slate-700 mb-2">Backend Emergency Protocol</h4>
               {triggerStatus ? (
                 <div className="flex flex-col gap-2">
                   <p className="text-sm text-red-600 font-bold bg-red-100 px-3 py-2 rounded-lg">{triggerStatus.status}</p>
                   <p className="text-sm font-medium">{triggerStatus.instructions}</p>
                   <div className="mt-2 text-sm">
                     <span className="font-bold">Nearby Facilities Loaded: </span>
                     {triggerStatus.nearby_hospitals?.map((h: any, i: number) => (
                        <span key={i} className="block mt-1 text-slate-600">• {h.name} ({h.distance}) - {h.phone}</span>
                     ))}
                   </div>
                 </div>
               ) : (
                 <p className="text-slate-500 text-sm italic">Connecting to dispatch...</p>
               )}
            </div>

            <Link to="/dashboard" className="inline-flex items-center gap-2 text-slate-500 hover:text-slate-800 font-medium transition-colors">
              <ChevronLeft size={20} /> Exit Emergency Mode
            </Link>
          </div>

          {/* Map Panel */}
          <div className="lg:col-span-2">
            <div className="flex justify-between items-end mb-4">
              <h3 className="text-xl font-bold text-slate-800">Nearby Cardiac Hospitals</h3>
              <span className="text-sm font-medium text-emerald-600 bg-emerald-50 px-3 py-1 rounded-full border border-emerald-100">
                Location Tracking Active
              </span>
            </div>
            {/* 
              HospitalMap will automatically attempt to fetch GeoLocation.
              Pass VITE_GOOGLE_MAPS_API_KEY in .env to activate real Google Maps instead of mock fallback.
            */}
            <HospitalMap 
              apiKey={import.meta.env.VITE_GOOGLE_MAPS_API_KEY || ""} 
              hospitals={triggerStatus?.nearby_hospitals || []}
            />
          </div>

        </div>
      </div>
    </div>
  );
};

export default EmergencyMode;
