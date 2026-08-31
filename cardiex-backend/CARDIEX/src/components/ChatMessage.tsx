import React from 'react';
import ReactMarkdown from 'react-markdown';
import { Bot, User, AlertTriangle } from 'lucide-react';

export interface MessageProps {
  id: string;
  sender: 'ai' | 'user';
  text: string;
  sources?: string[];
  warnings?: string[];
}

const ChatMessage: React.FC<MessageProps> = ({ sender, text, sources, warnings }) => {
  const isAI = sender === 'ai';

  return (
    <div className={`flex gap-4 w-full ${isAI ? 'justify-start' : 'justify-end'}`}>
      {/* AI Avatar */}
      {isAI && (
        <div className="w-10 h-10 rounded-full bg-indigo-100 flex items-center justify-center shrink-0 border border-indigo-200">
          <Bot size={20} className="text-indigo-600" />
        </div>
      )}

      {/* Message Bubble */}
      <div className={`max-w-[80%] flex flex-col gap-2 ${!isAI ? 'items-end' : 'items-start'}`}>
        <div
          className={`px-5 py-3.5 rounded-2xl shadow-sm text-[15px] leading-relaxed ${
            isAI
              ? 'bg-white text-slate-700 border border-slate-200 rounded-tl-none prose prose-indigo max-w-none'
              : 'bg-indigo-600 text-white rounded-tr-none'
          }`}
        >
          {isAI ? (
            <ReactMarkdown
              components={{
                p: ({node, ...props}) => <p className="m-0 mb-2 last:mb-0" {...props} />,
                ul: ({node, ...props}) => <ul className="list-disc pl-4 my-2" {...props} />,
                li: ({node, ...props}) => <li className="mb-1" {...props} />
              }}
            >
              {text}
            </ReactMarkdown>
          ) : (
            text
          )}
        </div>

        {/* Sources/Citations Display */}
        {isAI && sources && sources.length > 0 && (
          <div className="flex gap-2 text-[11px] text-slate-400 font-medium tracking-wideuppercase ml-1 mt-1">
            <span className="opacity-80">Sources:</span>
            {sources.map((s, i) => (
               <span key={i} className="px-2 py-0.5 bg-slate-100 rounded-md border border-slate-200">{s}</span>
            ))}
          </div>
        )}

        {/* Emergency Warnings Display */}
        {warnings && warnings.includes("EMERGENCY_TRIGGER") && (
          <div className="bg-red-50 border border-red-200 p-3 rounded-xl mt-2 flex items-start gap-3 w-full animate-pulse shadow-sm">
             <AlertTriangle size={20} className="text-red-500 shrink-0 mt-0.5" />
             <div className="text-sm font-bold text-red-700">
                Critical distress keywords detected during chat. Please safely evaluate your symptoms immediately.
             </div>
          </div>
        )}
      </div>

      {/* User Avatar */}
      {!isAI && (
        <div className="w-10 h-10 rounded-full bg-slate-200 flex items-center justify-center shrink-0 border border-slate-300">
          <User size={20} className="text-slate-600" />
        </div>
      )}
    </div>
  );
};

export default ChatMessage;
