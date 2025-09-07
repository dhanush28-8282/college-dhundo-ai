import React, { useEffect, useRef, useState } from "react";
import { motion } from "framer-motion";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import "./ChatBot.css";

type Message = {
  from: "user" | "bot" | "system";
  text: string;
  id: string;
};

const Chat: React.FC = () => {
  const [messages, setMessages] = useState<Message[]>([
    {
      from: "bot",
      text: "Hi! I am **College Dhundo AI** 🤖\n\nHow can I help you today?",
      id: "init",
    },
  ]);
  const [input, setInput] = useState("");
  const [sending, setSending] = useState(false);
  const [sidebarOpen, setSidebarOpen] = useState(true);
  const messagesRef = useRef<HTMLDivElement | null>(null);

  // ✅ Fixed scrolling
  useEffect(() => {
    const scrollToBottom = () => {
      if (messagesRef.current) {
        messagesRef.current.scrollTop = messagesRef.current.scrollHeight;
      }
    };
    requestAnimationFrame(scrollToBottom);
  }, [messages]);

  const sendMessage = async () => {
    const text = input.trim();
    if (!text) return;

    const userMsg: Message = { from: "user", text, id: String(Date.now()) };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setSending(true);

    const typingId = "typing-" + Date.now();
    setMessages((prev) => [...prev, { from: "bot", text: "...", id: typingId }]);

    try {
      const payload = { message: text };

      let res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!res.ok) {
        res = await fetch("http://127.0.0.1:8000/api/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
      }

      const data = await res.json();
      const botText =
        data && (data.reply || data.message || data.text)
          ? data.reply || data.message || data.text
          : "Sorry, no response.";

      setMessages((prev) =>
        prev
          .filter((m) => m.id !== typingId)
          .concat([{ from: "bot", text: botText, id: "bot-" + Date.now() }])
      );
    } catch (err) {
      console.error(err);
      setMessages((prev) =>
        prev
          .filter((m) => m.id !== typingId)
          .concat([
            {
              from: "bot",
              text: "⚠️ Failed to reach backend. Make sure server is running.",
              id: "bot-err",
            },
          ])
      );
    } finally {
      setSending(false);
    }
  };

  const onKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div className="chat-layout">
      {/* Sidebar */}
      <motion.aside
        className="sidebar"
        initial={{ x: -250 }}
        animate={{ x: sidebarOpen ? 0 : -250 }}
        transition={{ type: "spring", stiffness: 100 }}
      >
        <h2>📚 College Dhundo</h2>
        <ul>
          <li>New Chat</li>
          <li>Saved Colleges</li>
          <li>Profile</li>
        </ul>
      </motion.aside>

      {/* Main Chat */}
      <main className="chat-main">
        <header className="chat-topbar">
          <button onClick={() => setSidebarOpen(!sidebarOpen)}>
            {sidebarOpen ? "☰ Close" : "☰ Menu"}
          </button>
          <h1>College Dhundo AI</h1>
        </header>

        <section className="chat-panel">
          <div className="chat-messages" ref={messagesRef} aria-live="polite">
            {messages.map((msg) => (
              <motion.div
                key={msg.id}
                className={`message ${msg.from}`}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <div className="bubble">
                  <ReactMarkdown remarkPlugins={[remarkGfm]}>
                    {msg.text}
                  </ReactMarkdown>
                </div>
              </motion.div>
            ))}
          </div>

          <div className="chat-input">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={onKeyDown}
              placeholder="Type your question and press Enter..."
              disabled={sending}
            />
            <button onClick={sendMessage} disabled={sending || !input.trim()}>
              {sending ? "..." : "Send"}
            </button>
          </div>
        </section>
      </main>
    </div>
  );
};

export default Chat;
