import React, { useState, useEffect } from 'react';
import styles from './RAGChatbot.module.css';

const RAGChatbot = ({ chapterContext = "" }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [isChatOpen, setIsChatOpen] = useState(false);

  const toggleChat = () => {
    setIsChatOpen(!isChatOpen);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    // Add user message to chat
    const userMessage = { id: Date.now(), text: inputValue, sender: 'user' };
    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    // Clear input
    setInputValue('');

    try {
      // In a real implementation, this would call the backend API
      // For now, we'll simulate a response
      await new Promise(resolve => setTimeout(resolve, 1000));

      // Simulated response - in real implementation, this would come from the backend
      const botMessage = {
        id: Date.now() + 1,
        text: `I found some information related to "${inputValue}". This is a simulated response. In the full implementation, this would be a grounded response from the RAG system based on the book content.`,
        sender: 'bot'
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      const errorMessage = {
        id: Date.now() + 1,
        text: 'Sorry, I encountered an error processing your request.',
        sender: 'bot'
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={styles.chatContainer}>
      <button className={styles.chatToggle} onClick={toggleChat}>
        {isChatOpen ? '×' : '?'}
      </button>

      {isChatOpen && (
        <div className={styles.chatWindow}>
          <div className={styles.chatHeader}>
            <h4>Book Assistant</h4>
            <p className={styles.chatSubheader}>Ask questions about this content</p>
          </div>

          <div className={styles.chatMessages}>
            {messages.length === 0 ? (
              <div className={styles.welcomeMessage}>
                <p>Hello! I'm your book assistant. Ask me questions about the content, and I'll provide answers based solely on the book's information.</p>
              </div>
            ) : (
              messages.map((message) => (
                <div
                  key={message.id}
                  className={`${styles.message} ${
                    message.sender === 'user' ? styles.userMessage : styles.botMessage
                  }`}
                >
                  <div className={styles.messageText}>{message.text}</div>
                </div>
              ))
            )}

            {isLoading && (
              <div className={`${styles.message} ${styles.botMessage}`}>
                <div className={styles.typingIndicator}>
                  <div className={styles.dot}></div>
                  <div className={styles.dot}></div>
                  <div className={styles.dot}></div>
                </div>
              </div>
            )}
          </div>

          <form onSubmit={handleSubmit} className={styles.chatInputForm}>
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              placeholder="Ask a question about this content..."
              className={styles.chatInput}
              disabled={isLoading}
            />
            <button type="submit" disabled={isLoading || !inputValue.trim()} className={styles.sendButton}>
              →
            </button>
          </form>
        </div>
      )}
    </div>
  );
};

export default RAGChatbot;