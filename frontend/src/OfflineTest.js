// 离线学习功能测试
import React, useState, useEffect from 'react';
import ApiService from './services/api_optimized';
import OfflineLearningManager from './services/offline_manager';

const OfflineTest = () => {
  const [onlineStatus, setOnlineStatus] = useState(true);
  const [words, setWords] = useState(null);
  const [progress, setProgress] = useState(null);
  const [dialog, setDialog] = useState(null);
  const [message, setMessage] = useState('');
  const [response, setResponse] = useState('');

  useEffect(() => {
    const apiService = new ApiService();
    const offlineManager = new OfflineLearningManager();
    
    // 初始化离线缓存
    offlineManager.initOfflineCache();
    
    // 监听网络状态
    setOnlineStatus(navigator.onLine);
    window.addEventListener('online', () => setOnlineStatus(true));
    window.addEventListener('offline', () => setOnlineStatus(false));
    
    // 测试离线功能
    testOfflineFunctionality(apiService, offlineManager);
    
    return () => {
      window.removeEventListener('online', () => setOnlineStatus(true));
      window.removeEventListener('offline', () => setOnlineStatus(false));
    };
  }, []);

  const testOfflineFunctionality = async (apiService, offlineManager) => {
    try {
      // 测试离线单词获取
      const offlineWords = offlineManager.getCachedWords();
      console.log('离线单词:', offlineWords);
      
      // 测试离线进度获取
      const offlineProgress = offlineManager.getCachedProgress();
      console.log('离线进度:', offlineProgress);
      
      // 测试离线对话
      const offlineDialogResult = await offlineManager.offlineDialog('离线测试');
      console.log('离线对话:', offlineDialogResult);
      
      if (offlineWords) {
        setWords(offlineWords);
      }
      
      if (offlineProgress) {
        setProgress(offlineProgress);
      }
      
      if (offlineDialogResult) {
        setDialog(offlineDialogResult);
      }
    } catch (error) {
      console.error('离线功能测试失败:', error);
    }
  };

  const handleWordTest = async (wordId) => {
    try {
      const offlineManager = new OfflineLearningManager();
      
      const result = await offlineManager.offlineWordTest(wordId, 'multiple_choice', ['answer1', 'answer2']);
      
      console.log('离线单词测试结果:', result);
      setMessage(`离线单词测试成功: ${result.message}`);
    } catch (error) {
      setMessage(`离线单词测试失败: ${error.message}`);
    }
  };

  const handleSyncData = async () {
    const offlineManager = new OfflineLearningManager();
    
    const result = await offlineManager.syncOfflineData();
    
    if (result) {
      setMessage('离线数据同步成功');
    } else {
      setMessage('离线数据同步失败');
    }
  };

  const handleSendMessage = async () => {
    const offlineManager = new OfflineLearningManager();
    
    const result = await offlineManager.offlineDialog(response);
    setResponse(result.response);
  };

  return (
    <div className="p-6 bg-gray-100">
      <h1 className="text-2xl font-bold mb-4">离线学习功能测试</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* 网络状态 */}
        <div className="bg-white shadow rounded-lg p-4">
          <h2 className="text-lg font-semibold mb-2">网络状态</h2>
          <div className={`px-4 py-2 rounded ${onlineStatus ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'}`}>
            {onlineStatus ? '在线连接可用' : '离线模式'}
          </div>
        </div>
        
        {/* 离线缓存 */}
        <div className="bg-white shadow rounded-lg p-4">
          <h2 className="text-lg font-semibold mb-2">离线缓存</h2>
          <div className="space-y-2">
            <button 
              onClick={() => handleWordTest(1)}
              className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600"
            >
              测试离线单词测试
            </button>
            <button 
              onClick={handleSyncData}
              className="bg-green-500 text-white px-4 py-2 rounded hover:bg-green-600"
            >
              同步离线数据
            </button>
          </div>
        </div>
      </div>
      
      {/* 离线对话 */}
      <div className="bg-white shadow rounded-lg p-4 mt-4">
        <h2 className="text-lg font-semibold mb-2">离线对话</h2>
        <div className="flex space-x-2">
          <input 
            type="text"
            value={response}
            onChange={(e) => setResponse(e.target.value)}
            placeholder="输入对话内容"
            className="border rounded px-3 py-2 w-full"
          />
          <button 
            onClick={handleSendMessage}
            className="bg-purple-500 text-white px-4 py-2 rounded hover:bg-purple-600"
          >
            离线对话
          </button>
        </div>
        {dialog && (
          <div className="mt-4 p-3 bg-gray-50 rounded">
            <h3 className="font-medium">离线对话结果</h3>
            <p className="mt-2">{dialog.response}</p>
            <div className="text-sm text-gray-500 mt-2">
              <p>对话类型: {dialog.dialog_type}</p>
              <p>情绪检测: {dialog.emotion}</p>
              <p>离线ID: {dialog.offline_id}</p>
            </div>
          </div>
        )}
      </div>
      
      {/* 离线数据 */}
      <div className="bg-white shadow rounded-lg p-4 mt-4">
        <h2 className="text-lg font-semibold mb-2">离线数据</h2>
        <div className="grid grid-cols-1 md:grid-cols{2 gap-4">
          <div>
            <h3 className="font-medium">离线单词</h3>
            {words && (
              <div className="mt-2">
                <p>单词数量: {words.count}</p>
                <p>数据来源: {words.source}</p>
                <p>缓存时间: {new Date(words.timestamp).toLocaleString()}</p>
              </div>
            )}
          </div>
          <div>
            <h3 className="font-medium">离线学习进度</h3>
            {progress && (
              <div className="mt-2">
                <p>累计单词: {progress.total_words_learned}</p>
                <p>今日单词: {progress.daily_words_learned}</p>
                <p>坚持天数: {progress.streak_days}</p>
                <p>平均分数: {progress.average_score}</p>
                <p>数据来源: {progress.source}</p>
              </div>
            )}
          </div>
        </div>
      </div>
      
      {/* 消息 */}
      {message && (
        <div className="mt-4 p-3 bg-blue-100 border border-blue-300 rounded">
          <p>{message}</p>
        </div>
      )}
      
      {/* 离线功能说明 */}
      <div className="mt-6 bg-gray-50 p-4 rounded">
        <h3 className="text-lg font-semibold mb-2">离线功能说明</h3>
        <ul className="list-disc pl-5 space-y-1">
          <li>离线缓存可以在网络不可用时使用</li>
          <li>单词、进度、对话历史都会被缓存</li>
          <li>离线对话使用简单模板生成回复</li>
          <li>离线单词测试会记录分数和进度</li>
          <li>当网络恢复时，可以同步离线数据到服务器</li>
          <li>缓存有效期: 7天</li>
        </ul>
      </div>
    </div>
  );
};

export default OfflineTest;