import React, { useState, useRef, useEffect } from 'react';
import { api } from '../services/api';
import { Bot, User as UserIcon, Send, ShieldAlert, FileText, ArrowLeft, Ban, X, MessageSquare } from 'lucide-react';
import { Link, useLocation } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';

interface Message {
  id: string;
  role: 'user' | 'agent';
  content: string;
  warning?: string | null;
  sources?: string[];
  requiresTriage?: boolean;
  domainRejected?: boolean;
}

const SUGGESTED_QUESTIONS = [
  "What is my cardiac risk level?",
  "Explain my blood pressure trends",
  "Are my vitals normal today?",
];

interface AIChatProps {
  isEmbedded?: boolean;
  isFloating?: boolean;
}

const AIChat: React.FC<AIChatProps> = ({ isEmbedded = false, isFloating = false }) => {
  const [messages, setMessages] = useState<Message[]>([{
    id: '1',
    role: 'agent',
    content: "Hi! I'm your Nexus Health AI — a domain-restricted cardiac intelligence assistant.\n\nI have secure access to your risk profile, vitals history, and medical knowledge base. How can I help you regarding your cardiovascular health today?",
    sources: ["Nexus LLM Engine"]
  }]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [isOpen, setIsOpen] = useState(false); // For floating mode
  const messagesEndRef = useRef<HTMLDivElement>(null);
  
  // To avoid showing on login/register if floating
  const location = useLocation();
  const hideFloating = isFloating && (location.pathname === '/login' || location.pathname === '/register');

  useEffect(() => {
    if ((isOpen || !isFloating) && messagesEndRef.current) {
        messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages, loading, isOpen, isFloating]);

  const sendMessage = async (text: string) => {
    if (!text.trim() || loading) return;

    const userMessage: Message = { id: Date.now().toString(), role: 'user', content: text };
    setMessages(prev => [...prev, userMessage]);
    setInput(''); setLoading(true);

    try {
      const activeProfileId = localStorage.getItem('active_profile_id') || '';
      const endpoint = activeProfileId ? `/ai/chat?profile_id=${activeProfileId}` : '/ai/chat';
      const response = await api.post(endpoint, { query: text });
      const data = response.data;

      const agentMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'agent',
        content: data.answer,
        sources: data.sources || [],
        warning: data.warning,
        requiresTriage: data.requires_triage,
        domainRejected: data.domain_rejected,
      };

      setMessages(prev => [...prev, agentMessage]);
    } catch (err) {
      console.error(err);
      setMessages(prev => [...prev, {
        id: (Date.now() + 1).toString(),
        role: 'agent',
        content: "I encountered a communication error. Please try again.",
      }]);
    } finally {
      setLoading(false);
    }
  };

  const handleSend = (e: React.FormEvent) => {
    e.preventDefault();
    sendMessage(input);
  };

  const getBubbleStyle = (msg: Message) => {
    if (msg.role === 'user') return 'bg-indigo-600 text-white rounded-tr-sm shadow-md';
    if (msg.requiresTriage) return 'bg-rose-50 text-rose-900 border-2 border-rose-300 rounded-tl-sm font-medium shadow-sm';
    if (msg.domainRejected) return 'bg-amber-50 text-amber-900 border border-amber-200 rounded-tl-sm shadow-sm';
    return 'bg-white border border-slate-100 text-slate-800 rounded-tl-sm shadow-sm';
  };

  const ChatContent = (
      <>
        {/* Header */}
        <div className={`bg-white/90 backdrop-blur-xl shrink-0 border-b border-slate-100 flex items-center justify-between z-10 ${isFloating ? 'p-4 rounded-t-3xl' : 'p-5 rounded-t-3xl border'}`}>
          <div className="flex items-center gap-4">
            {!isEmbedded && !isFloating && (
                <Link to="/dashboard" className="p-2 hover:bg-slate-100 rounded-full transition-colors">
                <ArrowLeft className="text-slate-600" size={22} />
                </Link>
            )}
            <div className="w-10 h-10 bg-gradient-to-br from-indigo-500 to-rose-500 rounded-xl flex items-center justify-center text-white shadow-lg shrink-0 -rotate-3">
                <Bot size={20} />
            </div>
            <div>
                <h1 className="text-lg font-black text-slate-800 flex items-center gap-2">Nexus AI</h1>
                <p className="text-slate-400 text-xs font-bold uppercase tracking-widest mt-0.5">Cardiac Intelligence</p>
            </div>
          </div>
          {isFloating && (
              <button onClick={() => setIsOpen(false)} className="p-2 text-slate-400 hover:text-slate-600 hover:bg-slate-100 rounded-full transition-colors">
                  <X size={20} />
              </button>
          )}
        </div>

        {/* Messages */}
        <div className={`flex-1 overflow-y-auto p-5 space-y-6 ${!isFloating ? 'bg-slate-50/50' : 'bg-slate-50/80 custom-scrollbar'}`}>
          {messages.map((msg) => (
            <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} key={msg.id} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div className={`flex max-w-[85%] gap-3 ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
                {/* Avatar */}
                <div className={`shrink-0 w-8 h-8 rounded-xl flex items-center justify-center shadow-sm ${msg.role === 'user' ? 'bg-slate-200 text-slate-600' : msg.requiresTriage ? 'bg-rose-600 text-white animate-pulse' : msg.domainRejected ? 'bg-amber-400 text-white' : 'bg-indigo-100 text-indigo-600'}`}>
                  {msg.role === 'user' ? <UserIcon size={16} /> : msg.requiresTriage ? <ShieldAlert size={16} /> : msg.domainRejected ? <Ban size={16} /> : <Bot size={16} />}
                </div>

                <div className={`flex flex-col ${msg.role === 'user' ? 'items-end' : 'items-start'}`}>
                  {msg.requiresTriage && (
                    <div className="mb-2 bg-rose-600 text-white text-[10px] font-black uppercase tracking-wider px-3 py-1.5 rounded-full flex items-center gap-1.5 shadow-md">
                      <ShieldAlert size={12} /> Triage Protocol Active
                    </div>
                  )}
                  {msg.domainRejected && (
                    <div className="mb-2 bg-amber-500 text-white text-[10px] font-black uppercase tracking-wider px-3 py-1.5 rounded-full flex items-center gap-1.5 shadow-md">
                      <Ban size={12} /> External Query Blocked
                    </div>
                  )}

                  <div className={`px-4 py-3 text-sm leading-relaxed whitespace-pre-line ${getBubbleStyle(msg)}`}>
                    {msg.content}
                  </div>

                  {msg.role === 'agent' && msg.sources && msg.sources.length > 0 && !msg.requiresTriage && !msg.domainRejected && (
                    <div className="flex items-center gap-1 mt-2 text-[10px] text-slate-400 font-bold uppercase flex-wrap">
                      <FileText size={10} /> source:
                      {msg.sources.map((s, i) => (
                        <span key={i} className="bg-slate-100 text-slate-500 px-2 py-0.5 rounded-md">
                          {s.replace(/_/g, ' ')}
                        </span>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            </motion.div>
          ))}

          {loading && (
            <div className="flex justify-start">
              <div className="flex gap-3 items-center">
                <div className="shrink-0 w-8 h-8 rounded-xl bg-indigo-100 text-indigo-600 flex items-center justify-center">
                  <Bot size={16} />
                </div>
                <div className="bg-white border border-slate-100 px-4 py-3 rounded-2xl rounded-tl-sm flex items-center gap-1.5 shadow-sm">
                  <span className="w-2 h-2 bg-indigo-300 rounded-full animate-bounce"></span>
                  <span className="w-2 h-2 bg-indigo-400 rounded-full animate-bounce" style={{ animationDelay: '0.15s' }}></span>
                  <span className="w-2 h-2 bg-indigo-500 rounded-full animate-bounce" style={{ animationDelay: '0.3s' }}></span>
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Input area */}
        <div className={`bg-white/90 backdrop-blur-xl border-t border-slate-100 shrink-0 ${isFloating ? 'rounded-b-3xl' : 'rounded-b-3xl border'}`}>
            {messages.length <= 1 && (
                <div className="px-4 py-2 border-b border-slate-50 flex gap-2 overflow-x-auto custom-scrollbar">
                    {SUGGESTED_QUESTIONS.map((q) => (
                    <button key={q} onClick={() => sendMessage(q)} className="text-xs bg-indigo-50/50 hover:bg-indigo-100 text-indigo-700 font-bold px-3 py-1.5 rounded-xl border border-indigo-100/50 transition-colors whitespace-nowrap shrink-0">
                        {q}
                    </button>
                    ))}
                </div>
            )}
            <div className="p-3">
                <form onSubmit={handleSend} className="relative flex items-center">
                    <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    placeholder="Ask about your heart health..."
                    className="w-full bg-slate-50 border border-slate-200 text-slate-900 px-4 py-3 rounded-2xl focus:outline-none focus:ring-2 focus:ring-indigo-400 focus:bg-white transition-all shadow-inner pr-12 text-sm font-medium"
                    disabled={loading}
                    />
                    <button
                        type="submit"
                        disabled={!input.trim() || loading}
                        className="absolute right-2 w-8 h-8 bg-indigo-600 hover:bg-indigo-700 text-white rounded-xl flex items-center justify-center transition-colors disabled:opacity-40 disabled:cursor-not-allowed shadow-md"
                    >
                        <Send size={14} className="translate-x-0.5" />
                    </button>
                </form>
            </div>
        </div>
      </>
  );

  if (hideFloating) return null;

  if (isFloating) {
      return (
          <div className="fixed bottom-6 right-6 z-[100] flex flex-col items-end">
              <AnimatePresence>
                  {isOpen && (
                      <motion.div 
                          initial={{ opacity: 0, scale: 0.9, y: 20 }}
                          animate={{ opacity: 1, scale: 1, y: 0 }}
                          exit={{ opacity: 0, scale: 0.9, y: 20 }}
                          transition={{ type: "spring", stiffness: 300, damping: 25 }}
                          className="w-[450px] h-[70vh] min-h-[550px] max-h-[850px] mb-4 bg-white/70 backdrop-blur-2xl rounded-3xl shadow-[0_20px_60px_-15px_rgba(0,0,0,0.3)] border border-white/80 flex flex-col overflow-hidden"
                      >
                          {ChatContent}
                      </motion.div>
                  )}
              </AnimatePresence>

              <button 
                  onClick={() => setIsOpen(!isOpen)}
                  className={`w-16 h-16 rounded-3xl shadow-2xl flex items-center justify-center transition-all duration-300 hover:scale-105 active:scale-95 ${isOpen ? 'bg-slate-800 text-white rotate-12 rounded-full' : 'bg-gradient-to-br from-indigo-600 to-rose-600 text-white'}`}
              >
                  {isOpen ? <X size={28} className="-rotate-12" /> : <MessageSquare size={28} className="fill-current opacity-20 absolute" />}
                  {!isOpen && <Bot size={32} className="relative z-10" />}
              </button>
          </div>
      );
  }

  return (
    <div className={`w-full max-w-7xl mx-auto flex flex-col ${!isEmbedded ? 'pb-16' : ''}`} style={{ height: isEmbedded ? '75vh' : 'calc(100vh - 80px)', minHeight: '600px' }}>
        {ChatContent}
    </div>
  );
};

export default AIChat;
