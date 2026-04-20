import React, useState, useEffect from 'react';
import ApiService from '../services/api';

function Progress() {
  const [progressData, setProgressData] = useState(null);
  const [dialogHistory, setDialogHistory] = useState([]);
  const [learningRecords, setLearningRecords] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);
  
  const apiService = new ApiService();
  
  useEffect(() => {
    fetchProgressData();
  }, []);

  const fetchProgressData = async () => {
    setIsLoading(true);
    setError(null);
    
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        window.location.href = '/';
        return;
      }
      
      // 获取学习进度
      const progressResult = await apiService.getLearningProgress();
      if (progressResult) {
        setProgressData(progressResult);
      }
      
      // 模拟对话历史
      setDialogHistory([
        { id: 1, dialog_content: 'hello', ai_response: 'Hello! How\'s your learning today? Ready to learn some new words?' },
        { id: 2, dialog_content: '这个单词有点难', ai_response: 'Don\'t worry if it\'s difficult - with practice, you\'ll master it.' },
        { id: 3, dialog_content: '我的进步怎么样', ai_response: 'Excellent progress! Your word knowledge is expanding. Maintain daily learning.' },
      ]);
      
      // 模拟学习记录
      setLearningRecords([
        { id: 1, word: 'computer', date: '2026-03-27', score: 85 },
        { id: 2, word: 'book', date: '2026-03-27', score: 95 },
        { id: 3, word: 'collaborate', date: '2026-03-27', score: 80 },
        { id: 4, word: 'professional', date: '2026-03-26', score: 90 },
        { id: 5, word: 'communication', date: '2026-03-26', score: 85 },
      ]);
      
      setIsLoading(false);
    } catch (error) {
      console.error('获取进度数据失败:', error);
      setError('获取进度数据失败，请重新登录');
      setIsLoading(false);
    }
  };
  
  if (isLoading) {
    return (
      <div className="min-h-screen bg-gray-100 p-8">
        <div className="max-w-6xl mx-auto">
          <div className="flex justify-center items-center h-64">
            <div className="text-center">
              <div className="text-gray-500">正在加载进度数据...</div>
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
        <h1 className="text-3xl font-bold text-gray-800 mb-8">学习进度</h1>
        
        {/* 学习统计 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">学习统计</h2>
          
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            <div className="bg-blue-100 p-4 rounded-lg">
              <p className="text-sm text-gray-700">累计学习天数</p>
              <p className="text-2xl font-bold text-blue-600">{progressData?.streak_days || 0}</p>
            </div>
            <div className="bg-green-100 p-4 rounded-lg">
              <p className="text-sm text-gray-700">累计单词数</p>
              <p className="text-2xl font-bold text-green-600">{progressData?.total_words_learned || 0}</p>
            </div>
            <div className="bg-yellow-100 p-4 rounded-lg">
              <p className="text-sm text-gray-700">今日单词</p>
              <p className="text-2xl font-bold text-yellow-600">{progressData?.daily_words_learned || 0}</p>
            </div>
            <div className="bg-purple-100 p-4 rounded-lg">
              <p className="text-sm text-gray-700">平均得分</p>
              <p className="text-2xl font-bold text-purple-600">{progressData?.average_score || 85}%</p>
            </div>
          </div>
          
          {/* 图表区域 */}
          <div className="mb-4">
            <h3 className="text-lg font-bold text-gray-800 mb-2">学习趋势</h3>
            <div className="bg-gray-100 p-4 rounded-lg">
              <div className="flex items-center h-24">
                <div className="w-1/4 h-16 bg-blue-500 rounded"></div>
                <div className="w-1/4 h-12 bg-blue-500 rounded"></div>
                <div className="w-1/4 h-20 bg-blue-500 rounded"></div>
                <div className="w-1/4 h-14 bg-blue-500 rounded"></div>
              </div>
            </div>
            <p className="mt-2 text-gray-500 text-center">最近7天的学习单词数趋势</p>
          </div>
        </div>
        
        {/* 对话历史 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">AI对话历史</h2>
          
          <div className="space-y-4">
            {dialogHistory.map((dialog) => (
              <div key={dialog.id} className="bg-gray-50 p-4 rounded-lg border border-gray-200">
                <div className="flex items-start mb-2">
                  <div className="bg-blue-500 text-white p-2 rounded mr-2">👤</div>
                  <p className="text-gray-700">{dialog.dialog_content}</p>
                </div>
                <div className="flex items-start">
                  <div className="bg-purple-500 text-white p-2 rounded mr-2">🤖</div>
                  <p className="text-gray-700">{dialog.ai_response}</p>
                </div>
                <p className="mt-2 text-gray-500 text-sm">对话ID: {dialog.id}</p>
              </div>
            ))}
          </div>
          
          <div className="mt-4">
            <button
              onClick={() => window.location.href = '/learning'}
              className="bg-purple-500 text-white p-3 rounded-lg font-semibold hover:bg-purple-600 transition"
            >
              继续和AI对话
            </button>
          </div>
        </div>
        
        {/* 学习记录 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">最近学习记录</h2>
          
          <div className="mb-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {learningRecords.map((record) => (
                <div key={record.id} className="bg-gray-100 p-4 rounded-lg">
                  <div className="flex justify-between items-center">
                    <div>
                      <p className="font-medium">{record.word}</p>
                      <p className="text-gray-500 text-sm">{record.date}</p>
                    </div>
                    <div className="bg-green-100 p-2 rounded">
                      <p className="font-bold text-green-600">{record.score}分</p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
          
          <div className="mt-4">
            <button
              onClick={() => window.location.href = '/test'}
              className="bg-yellow-500 text-white p-3 rounded-lg font-semibold hover:bg-yellow-600 transition"
            >
              查看更多测试记录
            </button>
          </div>
        </div>
        
        {/* 成就 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">学习成就</h2>
          
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
              <div className="text-center">
                <div className="w-12 h-12 bg-blue-500 rounded-full mx-auto mb-2 flex items-center justify-center">
                  <span className="text-white font-bold">🎯</span>
                </div>
                <p className="text-sm font-semibold text-blue-600">学习目标达成</p>
              </div>
            </div>
            <div className="bg-green-50 p-4 rounded-lg border border-green-200">
              <div className="text-center">
                <div className="w-12 h-12 bg-green-500 rounded-full mx-auto mb-2 flex items-center justify-center">
                  <span className="text-white font-bold">📈</span>
                </div>
                <p className="text-sm font-semibold text-green-600">连续学习7天</p>
              </div>
            </div>
            <div className="bg-yellow-50 p-4 rounded-lg border border-yellow-200">
              <div className="text-center">
                <div className="w-12 h-12 bg-yellow-500 rounded-full mx-auto mb-2 flex items-center justify-center">
                  <span className="text-white font-bold">🏆</span>
                </div>
                <p className="text-sm font-semibold text-yellow-600">高分成就</p>
              </div>
            </div>
            <div className="bg-purple-50 p-4 rounded-lg border border-purple-200">
              <div className="text-center">
                <div className="w-12 h-12 bg-purple-500 rounded-full mx-auto mb-2 flex items-center justify-center">
                  <span className="text-white font-bold">🤖</span>
                </div>
                <p className="text-sm font-semibold text-purple-600">AI对话达人</p>
              </div>
            </div>
          </div>
        </div>
        
        {/* 操作按钮 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
          <h2 className="text-xl font-bold text-gray-800 mb-4">操作</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <button
              onClick={() => window.location.href = '/dashboard'}
              className="bg-blue-500 text-white p-4 rounded-lg font-semibold hover:bg-blue-600 transition"
            >
              返回Dashboard
            </button>
            <button
              onClick={() => window.location.href = '/learning'}
              className="bg-green-500 text-white p-4 rounded-lg font-semibold hover:bg-green-600 transition"
            >
              继续学习单词
            </button>
          </div>
          
          <div className="mt-4 text-center">
            <p className="text-gray-500">
              持续学习是成功的关键。每天坚持10分钟，一年后会看到惊人的进步。
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Progress;