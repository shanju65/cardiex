import React, { useEffect, useState } from 'react';
import { Users, ChevronDown } from 'lucide-react';
import { api } from '../services/api';

interface Profile {
  id: string;
  name: string;
  relationship: string;
}

const FamilySwitcher: React.FC<{ onProfileChange: (id: string | null) => void }> = ({ onProfileChange }) => {
  const [profiles, setProfiles] = useState<Profile[]>([]);
  const [selectedId, setSelectedId] = useState<string | null>(localStorage.getItem('active_profile_id'));
  const [isOpen, setIsOpen] = useState(false);

  useEffect(() => {
    const fetchProfiles = async () => {
      try {
        const { data } = await api.get('/family/list');
        setProfiles(data);
      } catch (e) {
        console.error("Failed to load family profiles", e);
      }
    };
    fetchProfiles();
  }, []);

  const handleSelect = (id: string | null) => {
    setSelectedId(id);
    if (id) {
      localStorage.setItem('active_profile_id', id);
    } else {
      localStorage.removeItem('active_profile_id');
    }
    setIsOpen(false);
    onProfileChange(id);
  };

  const activeProfile = profiles.find(p => p.id === selectedId);

  return (
    <div className="relative">
      <button 
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center gap-2 px-4 py-2.5 bg-white/70 backdrop-blur-md border border-white/40 rounded-full hover:bg-white shadow-sm transition-all duration-300 group"
      >
        <div className="bg-indigo-100 p-1 rounded-full group-hover:bg-indigo-200 transition-colors">
            <Users size={16} className="text-indigo-600" />
        </div>
        <span className="font-bold text-sm text-slate-700 pr-1">
          {activeProfile ? activeProfile.name : "My Health"}
        </span>
        <ChevronDown size={14} className={`text-slate-400 transition-transform duration-300 ${isOpen ? 'rotate-180' : ''}`} />
      </button>

      {isOpen && (
        <>
            <div className="fixed inset-0 z-40" onClick={() => setIsOpen(false)} />
            <div className="absolute right-0 top-full mt-2 w-64 bg-white/90 backdrop-blur-xl rounded-2xl shadow-2xl border border-white/50 overflow-hidden z-50 animate-in fade-in slide-in-from-top-2 duration-200">
            <div className="p-3 border-b border-slate-100 bg-slate-50/50">
                <p className="text-xs font-bold text-slate-500 uppercase tracking-widest pl-1">Viewing Context</p>
            </div>
            <button
                onClick={() => handleSelect(null)}
                className={`w-full text-left px-4 py-3.5 text-sm transition-all flex items-center gap-3 ${!selectedId ? 'bg-indigo-50/80 font-bold text-indigo-900 border-l-4 border-indigo-600' : 'hover:bg-slate-50 font-medium text-slate-700'}`}
            >
                <div className={`w-8 h-8 rounded-full flex items-center justify-center text-xs ${!selectedId ? 'bg-indigo-200 text-indigo-800' : 'bg-slate-200 text-slate-600'}`}>Me</div>
                Primary Profile
            </button>
            {profiles.map(p => (
                <button
                key={p.id}
                onClick={() => handleSelect(p.id)}
                className={`w-full text-left px-4 py-3.5 text-sm transition-all border-t border-slate-50 flex items-center gap-3 ${p.id === selectedId ? 'bg-rose-50/80 font-bold text-rose-900 border-l-4 border-rose-500' : 'hover:bg-slate-50 font-medium text-slate-700'}`}
                >
                <div className={`w-8 h-8 rounded-full flex items-center justify-center text-xs ${p.id === selectedId ? 'bg-rose-200 text-rose-800' : 'bg-slate-200 text-slate-600'}`}>
                    {p.name.charAt(0).toUpperCase()}
                </div>
                <div className="flex flex-col">
                    <span>{p.name}</span>
                    <span className="text-xs text-slate-400 font-normal">{p.relationship}</span>
                </div>
                </button>
            ))}
            </div>
        </>
      )}
    </div>
  );
};

export default FamilySwitcher;
