import React, { useState, useRef, useEffect } from 'react';
import { api } from '../services/api';
import ChatMessage from './ChatMessage';
import type { MessageProps } from './ChatMessage';
import { Send, Loader2 } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

const SUGGESTED_PROMPTS = [
  "Explain my risk score",
  "How can I reduce cholesterol?",
  "Is my blood pressure improving?",
  "What are the signs of a heart attack?"
];

const ChatWindow: React.FC = () => {
  const [messages, setMessages] = useState<MessageProps[]>([
    {
      id: '1',
      sender: 'ai',
      text: "Hello! I'm your Cardiex AI Assistant. I can analyze your health profile and answer any questions about your cardiac health. How can I help you today?"
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const navigate = useNavigate();

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = async (messageText: string) => {
    if (!messageText.trim()) return;

    const userMsg: MessageProps = {
      id: Date.now().toString(),
      sender: 'user',
      text: messageText
    };
    
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setLoading(true);

    try {
      const response = await api.post('/ai/chat', { message: messageText });
      const data = response.data;
      
      const aiMsg: MessageProps = {
         id: (Date.now() + 1).toString(),
         sender: 'ai',
         text: data.answer,
         sources: data.sources,
         warnings: data.warnings
      };
      
      setMessages(prev => [...prev, aiMsg]);
      
      // Safety integration: if AI returns emergency warning, route user or highlight it
      if (data.warnings && data.warnings.includes("EMERGENCY_TRIGGER")) {
         // Optionally force navigate or show persistent banner
         navigate('/emergency', { state: { result: { urgency_level: 'Emergency', analysis_result: { message: data.answer }, symptoms_reported: ["Critical Query terms"] } }});
      }
      
    } catch (error) {
      console.error(error);
      const errorMsg: MessageProps = {
        id: (Date.now() + 1).toString(),
        sender: 'ai',
        text: "I'm sorry, I'm having trouble connecting to the AI service right now. Please try again later."
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-[70vh] bg-white rounded-3xl shadow-lg border border-slate-100 overflow-hidden relative">
      {/* Header */}
      <div className="bg-indigo-600 p-4 text-white font-bold flex items-center justify-between z-10 shadow-sm relative">
         <div className="flex items-center gap-3">
             <div className="w-10 h-10 bg-white/20 rounded-full flex items-center justify-center backdrop-blur-sm shadow-inner">
               <span className="text-xl">🤖</span>
             </div>
             <div>
                <h3 className="text-lg">Cardio AI Assistant</h3>
                <div className="text-xs text-indigo-200 font-medium flex items-center gap-1.5">
                   <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
                   Online & Secure
                </div>
             </div>
         </div>
      </div>

      {/* Messages Area */}
      <div className="flex-1 overflow-y-auto p-6 space-y-6 bg-slate-50/50">
        {messages.map((msg) => (
          <ChatMessage key={msg.id} {...msg} />
        ))}
        {loading && (
          <div className="flex justify-start">
             <div className="bg-white border rounded-2xl px-5 py-4 shadow-sm flex items-center gap-3">
               <Loader2 className="animate-spin text-indigo-500" size={20} />
               <span className="text-sm font-medium text-slate-500">Analyzing your data...</span>
             </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {/* Suggested Prompts (only show if chat is relatively empty) */}
      {messages.length < 3 && !loading && (
         <div className="px-6 py-3 flex flex-wrap gap-2 bg-gradient-to-t from-white via-white to-transparent">
            {SUGGESTED_PROMPTS.map((prompt, i) => (
               <button 
                 key={i}
                 onClick={() => handleSend(prompt)}
                 className="text-xs font-semibold px-4 py-2 bg-indigo-50 text-indigo-700 hover:bg-indigo-100 rounded-full transition-colors border border-indigo-100"
               >
                  {prompt}
               </button>
            ))}
         </div>
      )}

      {/* Input Area */}
      <div className="p-4 bg-white border-t border-slate-100 z-10">
        <form 
          onSubmit={(e) => { e.preventDefault(); handleSend(input); }}
          className="relative max-w-4xl mx-auto flex items-end gap-3"
        >
          <div className="relative flex-1 bg-slate-50 border border-slate-200 focus-within:border-indigo-500 focus-within:ring-2 ring-indigo-100 rounded-2xl shadow-inner transition-all">
             <textarea
               value={input}
               onChange={(e) => setInput(e.target.value)}
               onKeyDown={(e) => {
                  if (e.key === 'Enter' && !e.shiftKey) {
                     e.preventDefault();
                     handleSend(input);
                  }
               }}
               placeholder="Ask about your heart health..."
               className="w-full bg-transparent p-4 outline-none resize-none max-h-32 min-h-[56px] text-slate-700"
               rows={1}
             />
          </div>
          <button 
            type="submit"
            disabled={!input.trim() || loading}
            className="w-14 h-14 shrink-0 bg-indigo-600 hover:bg-indigo-700 text-white rounded-2xl flex items-center justify-center shadow-md shadow-indigo-200 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
          >
             <Send size={22} className={input.trim() ? "translate-x-0.5" : ""} />
          </button>
        </form>
        <div className="text-center mt-3 text-[10px] text-slate-400 font-medium">
           AI can make mistakes. For severe symptoms, always use Emergency Mode or call 911 immediately.
        </div>
      </div>
    </div>
  );
};

export default ChatWindow;
