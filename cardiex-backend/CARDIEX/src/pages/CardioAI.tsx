import React from 'react';
import ChatWindow from '../components/ChatWindow';

const CardioAI: React.FC = () => {
  return (
    <div className="max-w-5xl mx-auto">
       <div className="mb-6">
          <h1 className="text-3xl font-black text-slate-800 mb-2">Cardio AI Assistant</h1>
          <p className="text-slate-500">Your personalized, AI-powered cardiac health advisor trained on your actual medical history.</p>
       </div>
       <ChatWindow />
    </div>
  );
};

export default CardioAI;
