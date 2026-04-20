import React, useState, useEffect from 'react';
import ApiService from '../services/api';

function WordLearning() {
  const [words, setWords] = useState([]);
  const [currentWordIndex, setCurrentWordIndex] = useState(0);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);
  const [aiResponse, setAiResponse] = useState('');
  const [userInput, setUserInput] = useState('');
  
  const apiService = new ApiService();
  
  useEffect(() => {
    fetchDailyWords();
  }, []);

  const fetchDailyWords = async () => {
    setIsLoading(true);
    setError(null);
    
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        window.location.href = '/';
        return;
      }
      
      const result = await apiService.getDailyWords();
      if (result && result.words) {
        setWords(result.words);
      }
      setIsLoading(false);
    } catch (error) {
      console.error('获取单词失败:', error);
      setError('获取单词失败，请重新登录');
      setIsLoading(false);
    }
  };
  
  const nextWord = () => {
    if (currentWordIndex < words.length - 1) {
      setCurrentWordIndex(currentWordIndex + 1);
    }
  };
  
  const previousWord = () => {
    if (currentWordIndex > 0) {
      setCurrentWordIndex(currentWordIndex - 1);
    }
  };
  
  const sendToAI = async () => {
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        window.location.href = '/';
        return;
      }
      
      const result = await apiService.aiDialog(userInput);
      if (result && result.response) {
        setAiResponse(result.response);
      }
    } catch (error) {
      console.error('AI对话失败:', error);
    }
  };
  
  const currentWord = words[currentWordIndex] || {};
  
  if (isLoading) {
    return (
      <div className="min-h-screen bg-gray-100 p-8">
        <div className="max-w-6xl mx-auto">
          <div className="flex justify-center items-center h-64">
            <div className="text-center">
              <div className="text-gray-500">正在加载单词...</div>
            </div>
          </div>
        </div>
      </div>
    );
  }
  
  if (error) {
    return (
      <div className="min-h-screen bg-gray-100 p-8">
        <div className="max-w-6xl mx-auto">
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {error}
          </div>
        </div>
      </div>
    );
  }
  
  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-800 mb-8">单词学习</h1>
        
        {/* 单词卡片 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <div className="flex justify-between mb-6">
            <button
              onClick={previousWord}
              disabled={currentWordIndex === 0}
              className="bg-gray-200 text-gray-700 p-3 rounded-lg font-semibold hover:bg-gray-300 disabled:opacity-50 transition"
            >
              上一个单词
            </button>
            <div className="text-gray-500">
              单词 {currentWordIndex + 1} / {words.length}
            </div>
            <button
              onClick={nextWord}
              disabled={currentWordIndex === words.length - 1}
              className="bg-blue-500 text-white p-3 rounded-lg font-semibold hover:bg-blue-600 disabled:opacity-50 transition"
            >
              下一个单词
            </button>
          </div>
          
          <div className="mb-6">
            <div className="flex items-center mb-4">
              <div className="bg-blue-500 text-white p-4 rounded-lg mr-4 font-bold">
                {currentWord.word || '单词'}
              </div>
              <div className="text-gray-700">
                <p className="text-lg">发音：{currentWord.pronunciation || 'pronunciation'}</p>
              </div>
            </div>
            
            <div className="mb-4">
              <h2 className="text-xl font-bold text-gray-800 mb-2">意思</h2>
              <p className="text-gray-700">{currentWord.meaning || 'meaning'}</p>
            </div>
            
            <div className="mb-4">
              <h2 className="text-xl font-bold text-gray-800 mb-2">例句</h2>
              <p className="text-gray-700">{currentWord.example_sentence || 'example sentence'}</p>
            </div>
            
            <div className="mb-4">
              <h2 className="text-xl font-bold text-gray-800 mb-2">难度级别</h2>
              <p className="text-gray-700">{currentWord.difficulty_level || '难度'} - {currentWord.category || '类别'}</p>
            </div>
          </div>
          
          <div className="flex justify-center">
            <button
              onClick={() => window.location.href = '/test'}
              className="bg-yellow-500 text-white p-4 rounded-lg font-semibold hover:bg-yellow-600 transition"
            >
              测试这个单词
            </button>
          </div>
        </div>
        
        {/* AI对话 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">和AI伙伴对话</h2>
          
          <div className="mb-4">
            <textarea
              value={userInput}
              onChange={(e) => setUserInput(e.target.value)}
              className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
              placeholder="向AI伙伴提问或分享学习心得..."
              rows="3"
            />
          </div>
          
          <div className="flex justify-between">
            <button
              onClick={sendToAI}
              className="bg-purple-500 text-white p-3 rounded-lg font-semibold hover:bg-purple-600 transition"
            >
              发送对话
            </button>
            <button
              onClick={() => setUserInput('')}
              className="bg-gray-500 text-white p-3 rounded-lg font-semibold hover:bg-gray-600 transition"
            >
              清空
            </button>
          </div>
          
          {aiResponse && (
            <div className="mt-4">
              <h3 className="text-lg font-bold text-gray-800 mb-2">AI伙伴回复</h3>
              <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
                <p className="text-gray-700">{aiResponse}</p>
              </div>
            </div>
          )}
          
          <div className="mt-6">
            <h3 className="text-lg font-bold text-gray-800 mb-2">建议提问</h3>
            <div className="grid grid-cols-2 gap-2">
              <button
                onClick={() => setUserInput('这个单词是什么意思？')}
                className="bg-gray-100 p-2 rounded-lg hover:bg-gray-200 transition"
              >
                这个单词是什么意思？
              </button>
              <button
                onClick={() => setUserInput('如何记住这个单词？')}
                className="bg-gray-100 p-2 rounded-lg hover:bg-gray-200 transition"
              >
                如何记住这个单词？
              </button>
              <button
                onClick={() => setUserInput('今天的学习感觉很好')}
                className="bg-gray-100 p-2 rounded-lg hover:bg-gray-200 transition"
              >
                今天的学习感觉很好
              </button>
              <button
                onClick={() => setUserInput('这个单词有点难')}
                className="bg-gray-100 p-2 rounded-lg hover:bg-gray-200 transition"
              >
                这个单词有点难
              </button>
            </div>
          </div>
        </div>
        
        {/* 学习进度 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
          <h2 className="text-xl font-bold text-gray-800 mb-4">今日学习进度</h2>
          <div className="mb-4">
            <div className="flex items-center">
              <div className="w-full bg-blue-200 rounded-full h-4">
                <div className="bg-blue-500 h-4 rounded-full" style={{ width: `${Math.round((currentWordIndex + 1) / words.length * 100)}%` }}></div>
              </div>
              <span className="ml-2 text-blue-600 font-bold">{Math.round((currentWordIndex + 1) / words.length * 100)}%</span>
            </div>
            <p className="mt-2 text-gray-600">
              已学习 {currentWordIndex + 1} 个单词，共 {words.length} 个单词
            </p>
          </div>
          
          <div className="flex justify-between">
            <button
              onClick={() => window.location.href = '/dashboard'}
              className="bg-gray-500 text-white p-3 rounded-lg font-semibold hover:bg-gray-600 transition"
            >
              返回Dashboard
            </button>
            <button
              onClick={() => window.location.href = '/progress'}
              className="bg-indigo-500 text-white p-3 rounded-lg font-semibold hover:bg-indigo-600 transition"
            >
              查看详细进度
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default WordLearning;