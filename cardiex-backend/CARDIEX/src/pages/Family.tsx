import React, { useState, useEffect } from 'react';
import { api } from '../services/api';

interface FamilyMember {
  id: string;
  name: string;
  age: number;
  relationship_type: string;
}

const Family = () => {
  const [members, setMembers] = useState<FamilyMember[]>([]);
  const [loading, setLoading] = useState(true);
  
  const [name, setName] = useState('');
  const [age, setAge] = useState('');
  const [relationship, setRelationship] = useState('Parent');

  const fetchMembers = async () => {
    try {
      const response = await api.get('/family/');
      setMembers(response.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchMembers();
  }, []);

  const handleAddMember = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await api.post('/family/', { name, age: parseInt(age), relationship_type: relationship });
      setName('');
      setAge('');
      fetchMembers();
    } catch (err) {
      console.error(err);
    }
  };

  return (
    <div className="max-w-5xl mx-auto space-y-8 animate-fade-in pb-16">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 tracking-tight">Family Monitoring</h1>
        <p className="text-gray-500 mt-2">Manage and track cardiac health for your loved ones from a single account.</p>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        
        {/* Form Column */}
        <div className="bg-white rounded-3xl p-6 shadow-sm border border-gray-100">
          <h2 className="text-xl font-semibold mb-6 text-gray-800">Add Family Member</h2>
          <form onSubmit={handleAddMember} className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Full Name</label>
              <input type="text" required value={name} onChange={(e) => setName(e.target.value)} className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-shadow outline-none" placeholder="e.g. John Doe"/>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Age</label>
              <input type="number" required value={age} onChange={(e) => setAge(e.target.value)} className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-shadow outline-none"/>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Relationship</label>
              <select value={relationship} onChange={(e) => setRelationship(e.target.value)} className="w-full px-4 py-3 rounded-xl border border-gray-200 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none">
                 <option value="Parent">Parent</option>
                 <option value="Spouse">Spouse</option>
                 <option value="Child">Child</option>
                 <option value="Other">Other Relative</option>
              </select>
            </div>
            <button type="submit" className="w-full mt-4 bg-blue-600 hover:bg-blue-700 text-white font-medium py-3 rounded-xl transition-colors shadow-sm shadow-blue-200">
              Link Profile
            </button>
          </form>
        </div>

        {/* List Column */}
        <div className="space-y-4">
          <h2 className="text-xl font-semibold mb-6 text-gray-800">Linked Profiles</h2>
          {loading ? (
             <div className="animate-pulse space-y-4">
                <div className="h-24 bg-gray-100 rounded-2xl w-full"></div>
                <div className="h-24 bg-gray-100 rounded-2xl w-full"></div>
             </div>
          ) : members.length === 0 ? (
             <div className="bg-gray-50 rounded-3xl p-12 text-center border border-gray-100 border-dashed">
                <p className="text-gray-500">No family members linked yet.</p>
             </div>
          ) : (
            <div className="grid gap-4">
              {members.map((m) => (
                 <div key={m.id} className="bg-white rounded-2xl p-6 border border-gray-100 shadow-sm flex justify-between items-center group cursor-pointer hover:border-blue-300 transition-colors">
                    <div className="flex items-center">
                       <div className="bg-blue-50 w-14 h-14 rounded-full flex items-center justify-center text-blue-600 font-bold text-xl mr-4">
                         {m.name.charAt(0)}
                       </div>
                       <div>
                         <h3 className="text-lg font-bold text-gray-900 group-hover:text-blue-600 transition-colors">{m.name}</h3>
                         <p className="text-sm text-gray-500">{m.relationship_type} • {m.age} yrs</p>
                       </div>
                    </div>
                    <button className="text-sm font-medium text-blue-600 bg-blue-50 hover:bg-blue-100 px-4 py-2 rounded-lg transition-colors">
                       Switch View
                    </button>
                 </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Family;
