import React, useState from 'react';

function DialogBox() {
  const [message, setMessage] = useState('');
  const [messages, setMessages] = useState([
    { type: 'ai', content: '你好！我是你的学习伙伴，今天想学习哪些单词？' },
    { type: 'user', content: '我想学习一些商务英语单词' },
    { type: 'ai', content: '好的，让我为你推荐一些商务英语单词...' }
  ]);
  
  const handleSend = async () {
    if (!message.trim()) return;
    
    const newMessage = { type: 'user', content: message };
    setMessages([...messages, newMessage]);
    
    // 发送到API
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/dialog/learn', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({ input: message })
      });
      
      const result = await response.json();
      
      const aiResponse = { type: 'ai', content: result.response };
      setMessages([...messages, newMessage, aiResponse]);
    } catch (error) {
      console.error('对话错误:', error);
    }
    
    setMessage('');
  };
  
  return (
    <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
      <div className="flex items-center mb-4">
        <div className="w-10 h-10 bg-blue-500 rounded-full mr-3"></div>
        <div>
          <h3 className="font-bold text-gray-800">AI学习伙伴</h3>
          <p className="text-gray-500">陪你学习英语单词</p>
        </div>
      </div>
      
      <div className="h-96 overflow-y-auto mb-4">
        {messages.map((msg, index) => (
          <div
            key={index}
            className={`mb-3 ${
              msg.type === 'ai'
                ? 'bg-blue-100'
                : 'bg-gray-100'
            } p-4 rounded-lg`}
          >
            <div className="flex items-start">
              {msg.type === 'ai' && (
                <div className="w-8 h-8 bg-blue-500 rounded-full mr-3"></div>
              )}
              {msg.type === 'user' && (
                <div className="w-8 h-8 bg-green-500 rounded-full mr-3"></div>
              )}
              <div className="flex-1">
                <p className="text-gray-800">{msg.content}</p>
              </div>
            </div>
          </div>
        ))}
      </div>
      
      <div className="flex mt-4">
        <input
          type="text"
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          className="flex-1 p-3 border border-gray-300 rounded-lg mr-3"
          placeholder="和你的伙伴说话..."
        />
        
        <button
          onClick={handleSend}
          className="px-4 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
        >
          发送
        </button>
      </div>
      
      <div className="mt-4 flex justify-around">
        <button
          className="px-3 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200"
        >
          询问进度
        </button>
        
        <button
          className="px-3 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200"
        >
          寻求鼓励
        </button>
        
        <button
          className="px-3 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200"
        >
          学习建议
        </button>
      </div>
    </div>
  );
}

export default DialogBox;