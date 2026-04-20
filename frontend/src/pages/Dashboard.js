import React, useState, useEffect from 'react';
import ApiService from '../services/api_optimized';

function Dashboard() {
  // 优化加载状态：增加细分状态
  const [loadingState, setLoadingState] = useState({
    wordsLoading: true,
    progressLoading: true,
    profileLoading: true
  });
  
  const [userData, setUserData] = useState({
    username: localStorage.getItem('username') || 'Test User',
    dailyTarget: 10,
    streakDays: 0,
    totalWordsLearned: 0,
    dailyWordsLearned: 0,
    averageScore: 0
  });
  
  const [words, setWords] = useState([]);
  const [error, setError] = useState(null);
  
  useEffect(() => {
    // 并行加载数据以提升用户体验
    fetchDashboardData();
  }, []);

  // 优化数据加载：并行请求 + 缓存
  const fetchDashboardData = async () => {
    const token = localStorage.getItem('token');
    if (!token) {
      window.location.href = '/';
      return;
    }
    
    const api = new ApiService();
    
    try {
      // 并行加载单词数据和学习进度
      const [wordsResponse, progressResponse] = await Promise.all([
        api.getDailyWords(),
        api.getLearningProgress()
      ]);
      
      if (wordsResponse && wordsResponse.words) {
        // 缓存单词数据
        localStorage.setItem('lastWords', JSON.stringify(wordsResponse.words));
        setWords(wordsResponse.words.slice(0, 5));
        setLoadingState({...loadingState, wordsLoading: false});
      }
      
      if (progressResponse) {
        setUserData({
          username: localStorage.getItem('username') || 'Test User',
          dailyTarget: 10,
          streakDays: progressResponse.streak_days || 0,
          totalWordsLearned: progressResponse.total_words_learned || 0,
          dailyWordsLearned: progressResponse.daily_words_learned || 0,
          averageScore: progressResponse.average_score || 0
        });
        setLoadingState({...loadingState, progressLoading: false});
      }
      
      // 获取用户信息（非核心，稍后加载）
      try {
        const profileResponse = await api.getUserProfile();
        if (profileResponse && profileResponse.username) {
          localStorage.setItem('username', profileResponse.username);
          setUserData({...userData, username: profileResponse.username});
        }
      } catch (profileError) {
        console.warn('用户信息获取失败:', profileError);
      }
      
    } catch (error) {
      console.error('获取数据失败:', error);
      setError('获取数据失败，请重新登录');
      setLoadingState({wordsLoading: false, progressLoading: false, profileLoading: false});
      
      // 尝试使用缓存数据
      const cachedWords = localStorage.getItem('lastWords');
      if (cachedWords) {
        setWords(JSON.parse(cachedWords).slice(0, 5));
      }
    }
  };

  const fetchDashboardData = async () => {
    setIsLoading(true);
    setError(null);
    
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        window.location.href = '/';
        return;
      }
      
      const api = new ApiService();
      
      // 获取每日单词
      const wordsResponse = await api.getDailyWords();
      if (wordsResponse && wordsResponse.words) {
        setWords(wordsResponse.words.slice(0, 5));
      }
      
      // 获取学习进度
      const progressResponse = await api.getLearningProgress();
      if (progressResponse) {
        setUserData({
          username: localStorage.getItem('username') || 'Test User',
          dailyTarget: 10,
          streakDays: progressResponse.streak_days || 0,
          totalWordsLearned: progressResponse.total_words_learned || 0,
          dailyWordsLearned: progressResponse.daily_words_learned || 0,
          averageScore: progressResponse.average_score || 0
        });
      }
      
      setIsLoading(false);
    } catch (error) {
      console.error('获取数据失败:', error);
      setError('获取数据失败，请重新登录');
      setIsLoading(false);
    }
  };

  const handleStartLearning = () => {
    window.location.href = '/learning';
  };
  
  const calculateProgressPercentage = () => {
    return Math.min(100, Math.round((userData.dailyWordsLearned / userData.dailyTarget) * 100));
  };
  
  const isLoading = loadingState.wordsLoading || loadingState.progressLoading;
  
  // 骨架屏：优先展示UI框架，渐进加载数据
  if (isLoading) {
    return (
      <div className="min-h-screen bg-gray-100 p-8">
        <div className="max-w-6xl mx-auto">
          <h1 className="text-3xl font-bold text-gray-800 mb-8">欢迎回来，{userData.username}!</h1>
          
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* AI伙伴介绍 - 骨架屏 */}
            <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
              <div className="flex items-center mb-6">
                <div className="w-16 h-16 bg-blue-500 rounded-full mr-4"></div>
                <div>
                  <h2 className="text-xl font-bold text-gray-800">你的学习伙伴</h2>
                  <p className="text-gray-500">陪你每天进步一点点</p>
                </div>
              </div>
              
              <div className="mb-6">
                <h3 className="font-semibold text-gray-700 mb-2">今日学习目标</h3>
                <div className="w-full bg-blue-200 rounded-full h-4 animate-pulse"></div>
                <p className="mt-2 text-gray-600">
                  加载中...
                </p>
              </div>
              
              <button className="w-full bg-blue-500 text-white p-4 rounded-lg font-semibold hover:bg-blue-600 transition">
                开始学习
              </button>
            </div>
            
            {/* 学习进度 - 骨架屏 */}
            <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
              <h2 className="text-xl font-bold text-gray-800 mb-4">学习进度</h2>
              
              <div className="grid grid-cols-2 gap-4 mb-6">
                <div className="bg-blue-100 p-4 rounded-lg animate-pulse">
                  <p className="text-sm text-gray-700">累计学习天数</p>
                  <p className="text-2xl font-bold text-blue-600">...</p>
                </div>
                <div className="bg-green-100 p-4 rounded-lg animate-pulse">
                  <p className="text-sm text-gray-700">累计单词数</p>
                  <p className="text-2xl font-bold text-green-600">...</p>
                </div>
                <div className="bg-yellow-100 p-4 rounded-lg animate-pulse">
                  <p className="text-sm text-gray-700">今日单词</p>
                  <p className="text-2xl font-bold text-yellow-600">...</p>
                </div>
                <div className="bg-purple-100 p-4 rounded-lg animate-pulse">
                  <p className="text-sm text-gray-700">平均得分</p>
                  <p className="text-2xl font-bold text-purple-600">...</p>
                </div>
              </div>
              
              <div className="mt-4">
                <h3 className="font-semibold text-gray-700 mb-2">最近学过的单词</h3>
                <div className="space-y-2">
                  {[1,2,3,4,5].map(key => (
                    <div key={key} className="flex items-center justify-between p-3 bg-gray-100 rounded-lg animate-pulse">
                      <span className="font-medium">...</span>
                      <span className="text-gray-500">...</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
            
            {/* 快速操作 - 骨架屏 */}
            <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
              <h2 className="text-xl font-bold text-gray-800 mb-4">快速操作</h2>
              
              <div className="space-y-4">
                <button className="w-full bg-green-500 text-white p-3 rounded-lg font-semibold">
                  继续学习
                </button>
                <button className="w-full bg-yellow-500 text-white p-3 rounded-lg font-semibold">
                  测试复习
                </button>
                <button className="w-full bg-purple-500 text-white p-3 rounded-lg font-semibold">
                  和伙伴对话
                </button>
                <button className="w-full bg-indigo-500 text-white p-3 rounded-lg font-semibold">
                  查看进度
                </button>
              </div>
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
          <h1 className="text-3xl font-bold text-gray-800 mb-8">AI Learning Partner</h1>
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {error}
            <button className="mt-2 bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600" onClick={fetchDashboardData}>
              重新加载
            </button>
          </div>
        </div>
      </div>
    );
  }
  
  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-800 mb-8">欢迎回来，{userData.username}!</h1>
        
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* AI伙伴介绍 */}
          <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
            <div className="flex items-center mb-6">
              <div className="w-16 h-16 bg-blue-500 rounded-full mr-4"></div>
              <div>
                <h2 className="text-xl font-bold text-gray-800">你的学习伙伴</h2>
                <p className="text-gray-500">陪你每天进步一点点</p>
              </div>
            </div>
            
            <div className="mb-6">
              <h3 className="font-semibold text-gray-700 mb-2">今日学习目标</h3>
              <div className="flex items-center">
                <div className="w-full bg-blue-200 rounded-full h-4">
                  <div className="bg-blue-500 h-4 rounded-full" style={{ width: `${calculateProgressPercentage()}%` }}></div>
                </div>
                <span className="ml-2 text-blue-600 font-bold">{calculateProgressPercentage()}%</span>
              </div>
              <p className="mt-2 text-gray-600">
                已学习 {userData.dailyWordsLearned} 个单词，目标 {userData.dailyTarget} 个单词
              </p>
            </div>
            
            <button
              onClick={handleStartLearning}
              className="w-full bg-blue-500 text-white p-4 rounded-lg font-semibold hover:bg-blue-600 transition"
            >
              开始学习
            </button>
          </div>
          
          {/* 学习进度 */}
          <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
            <h2 className="text-xl font-bold text-gray-800 mb-4">学习进度</h2>
            
            <div className="grid grid-cols-2 gap-4 mb-6">
              <div className="bg-blue-100 p-4 rounded-lg">
                <p className="text-sm text-gray-700">累计学习天数</p>
                <p className="text-2xl font-bold text-blue-600">{userData.streakDays}</p>
              </div>
              <div className="bg-green-100 p-4 rounded-lg">
                <p className="text-sm text-gray-700">累计单词数</p>
                <p className="text-2xl font-bold text-green-600">{userData.totalWordsLearned}</p>
              </div>
              <div className="bg-yellow-100 p-4 rounded-lg">
                <p className="text-sm text-gray-700">今日单词</p>
                <p className="text-2xl font-bold text-yellow-600">{userData.dailyWordsLearned}</p>
              </div>
              <div className="bg-purple-100 p-4 rounded-lg">
                <p className="text-sm text-gray-700">平均得分</p>
                <p className="text-2xl font-bold text-purple-600">{userData.averageScore}%</p>
              </div>
            </div>
            
            <div className="mt-4">
              <h3 className="font-semibold text-gray-700 mb-2">最近学过的单词</h3>
              <div className="space-y-2">
                {words.slice(0, 5).map(word => (
                  <div key={word.id} className="flex items-center justify-between p-3 bg-gray-100 rounded-lg">
                    <span className="font-medium">{word.word}</span>
                    <span className="text-gray-500">{word.meaning}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
          
          {/* 快速操作 */}
          <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
            <h2 className="text-xl font-bold text-gray-800 mb-4">快速操作</h2>
            
            <div className="space-y-4">
              <button
                onClick={() => window.location.href = '/learning'}
                className="w-full bg-green-500 text-white p-3 rounded-lg font-semibold hover:bg-green-600 transition"
              >
                继续学习
              </button>
              <button
                onClick={() => window.location.href = '/test'}
                className="w-full bg-yellow-500 text-white p-3 rounded-lg font-semibold hover:bg-yellow-600 transition"
              >
                测试复习
              </button>
              <button
                onClick={() => window.location.href = '/dialog'}
                className="w-full bg-purple-500 text-white p-3 rounded-lg font-semibold hover:bg-purple-600 transition"
              >
                和伙伴对话
              </button>
              <button
                onClick={() => window.location.href = '/progress'}
                className="w-full bg-indigo-500 text-white p-3 rounded-lg font-semibold hover:bg-indigo-600 transition"
              >
                查看进度
              </button>
            </div>
            
            <div className="mt-6">
              <h3 className="font-semibold text-gray-700 mb-2">今日提醒</h3>
              <p className="text-gray-600">
                "坚持学习，每天进步一点点。你的学习伙伴在这里支持你！"
              </p>
            </div>
          </div>
        </div>
        
        <div className="mt-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">我的成就</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
              <div className="text-center">
                <div className="w-10 h-10 bg-blue-500 rounded-full mx-auto mb-2"></div>
                <p className="text-sm font-semibold text-blue-600">7天坚持</p>
              </div>
            </div>
            <div className="bg-green-50 p-4 rounded-lg border border-green-200">
              <div className="text-center">
                <div className="w-10 h-10 bg-green-500 rounded-full mx-auto mb-2"></div>
                <p className="text-sm font-semibold text-green-600">50单词</p>
              </div>
            </div>
            <div className="bg-yellow-50 p-4 rounded-lg border border-yellow-200">
              <div className="text-center">
                <div className="w-10 h-10 bg-yellow-500 rounded-full mx-auto mb-2"></div>
                <p className="text-sm font-semibold text-yellow-600">高分成就</p>
              </div>
            </div>
            <div className="bg-purple-50 p-4 rounded-lg border border-purple-200">
              <div className="text-center">
                <div className="w-10 h-10 bg-purple-500 rounded-full mx-auto mb-2"></div>
                <p className="text-sm font-semibold text-purple-600">对话达人</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;