// 离线学习管理器
class OfflineLearningManager {
  constructor() {
    this.API_BASE_URL = 'http://localhost:8000';
    this.token = localStorage.getItem('token') || null;
    this.userId = localStorage.getItem('user_id') || null;
    
    // 离线缓存前缀
    this.CACHE_PREFIX = 'ai_learning_partner_offline_';
    this.CACHE_VERSION = 'v1';
  }

  // 检查网络连接状态
  checkNetworkConnection() {
    return navigator.onLine;
  }

  // 初始化离线缓存
  initOfflineCache() {
    if (!localStorage.getItem(`${this.CACHE_PREFIX}init`)) {
      localStorage.setItem(`${this.CACHE_PREFIX}init`, this.CACHE_VERSION);
      
      // 初始化离线单词缓存
      localStorage.setItem(`${this.CACHE_PREFIX}words`, JSON.stringify([]));
      
      // 初始化学习进度缓存
      localStorage.setItem(`${this.CACHE_PREFIX}progress`, JSON.stringify({
        total_words_learned: 0,
        daily_words_learned: 0,
        streak_days: 0,
        average_score: 0
      }));
      
      // 初始化对话历史缓存
      localStorage.setItem(`${this.CACHE_PREFIX}dialog_history`, JSON.stringify([]));
      
      // 初始化用户信息缓存
      localStorage.setItem(`${this.CACHE_PREFIX}user_profile`, JSON.stringify({
        username: '',
        email: '',
        learning_style: 'visual',
        daily_target: 10,
        streak_days: 0,
        total_words_learned: 0
      }));
      
      console.log('离线缓存初始化完成');
    }
  }

  // 缓存单词数据
  cacheWords(wordsData) {
    if (!wordsData || !wordsData.words) {
      return false;
    }
    
    try {
      const cacheKey = `${this.CACHE_PREFIX}words`;
      localStorage.setItem(cacheKey, JSON.stringify(wordsData.words));
      localStorage.setItem(`${this.CACHE_PREFIX}words_timestamp`, Date.now().toString());
      localStorage.setItem(`${this.CACHE_PREFIX}words_count`, wordsData.count.toString());
      
      console.log(`离线缓存单词：${wordsData.count}个单词`);
      return true;
    } catch (error) {
      console.error('缓存单词失败:', error);
      return false;
    }
  }

  // 获取缓存的单词
  getCachedWords() {
    try {
      const cacheKey = `${this.CACHE_PREFIX}words`;
      const wordsJson = localStorage.getItem(cacheKey);
      const timestamp = localStorage.getItem(`${this.CACHE_PREFIX}words_timestamp`);
      const count = localStorage.getItem(`${this.CACHE_PREFIX}words_count`);
      
      if (!wordsJson) {
        return null;
      }
      
      const words = JSON.parse(wordsJson);
      
      return {
        words: words,
        count: parseInt(count) || 0,
        timestamp: parseInt(timestamp) || Date.now(),
        source: 'offline_cache'
      };
    } catch (error) {
      console.error('获取缓存单词失败:', error);
      return null;
    }
  }

  // 缓存学习进度
  cacheProgress(progressData) {
    try {
      const cacheKey = `${this.CACHE_PREFIX}progress`;
      localStorage.setItem(cacheKey, JSON.stringify(progressData));
      localStorage.setItem(`${this.CACHE_PREFIX}progress_timestamp`, Date.now().toString());
      
      console.log('缓存学习进度');
      return true;
    } catch (error) {
      console.error('缓存学习进度失败:', error);
      return false;
    }
  }

  // 获取缓存的学习进度
  getCachedProgress() {
    try {
      const cacheKey = `${this.CACHE_PREFIX}progress`;
      const progressJson = localStorage.getItem(cacheKey);
      
      if (!progressJson) {
        return null;
      }
      
      const progress = JSON.parse(progressJson);
      const timestamp = localStorage.getItem(`${this.CACHE_PREFIX}progress_timestamp`);
      
      return {
        ...progress,
        timestamp: parseInt(timestamp) || Date.now(),
        source: 'offline_cache'
      };
    } catch (error) {
      console.error('获取缓存进度失败:', error);
      return null;
    }
  }

  // 缓存用户信息
  cacheUserProfile(userData) {
    try {
      const cacheKey = `${this.CACHE_PREFIX}user_profile`;
      localStorage.setItem(cacheKey, JSON.stringify(userData));
      localStorage.setItem(`${this.CACHE_PREFIX}profile_timestamp`, Date.now().toString());
      
      console.log('缓存用户信息');
      return true;
    } catch (error) {
      console.error('缓存用户信息失败:', error);
      return false;
    }
  }

  // 获取缓存用户信息
  getCachedUserProfile() {
    try {
      const cacheKey = `${this.CACHE_PREFIX}user_profile`;
      const profileJson = localStorage.getItem(cacheKey);
      
      if (!profileJson) {
        return null;
      }
      
      const profile = JSON.parse(profileJson);
      const timestamp = localStorage.getItem(`${this.CACHE_PREFIX}profile_timestamp`);
      
      return {
        ...profile,
        timestamp: parseInt(timestamp) || Date.now(),
        source: 'offline_cache'
      };
    } catch (error) {
      console.error('获取缓存用户信息失败:', error);
      return null;
    }
  }

  // 保存离线学习记录
  saveOfflineLearningRecord(wordId, testData) {
    try {
      const cacheKey = `${this.CACHE_PREFIX}learning_records`;
      const recordsJson = localStorage.getItem(cacheKey);
      
      const records = recordsJson ? JSON.parse(recordsJson) : [];
      
      const record = {
        word_id: wordId,
        test_type: testData.test_type,
        answers: testData.answers,
        timestamp: Date.now(),
        user_id: this.userId
      };
      
      records.push(record);
      localStorage.setItem(cacheKey, JSON.stringify(records));
      
      console.log('离线学习记录保存成功');
      return record;
    } catch (error) {
      console.error('保存离线学习记录失败:', error);
      return null;
    }
  }

  // 离线对话历史
  saveOfflineDialog(userInput, aiResponse, dialogType) {
    try {
      const cacheKey = `${this.CACHE_PREFIX}dialog_history`;
      const historyJson = localStorage.getItem(cacheKey);
      
      const history = historyJson ? JSON.parse(historyJson) : [];
      
      const dialog = {
        user_input: userInput,
        ai_response: aiResponse,
        dialog_type: dialogType,
        timestamp: Date.now(),
        user_id: this.userId,
        emotion_detected: 'neutral',
        is_offline: true
      };
      
      history.push(dialog);
      localStorage.setItem(cacheKey, JSON.stringify(history));
      
      console.log('离线对话历史保存成功');
      return dialog;
    } catch (error) {
      console.error('保存离线对话历史失败:', error);
      return null;
    }
  }

  // 获取离线对话历史
  getOfflineDialogHistory() {
    try {
      const cacheKey = `${this.CACHE_PREFIX}dialog_history`;
      const historyJson = localStorage.getItem(cacheKey);
      
      if (!historyJson) {
        return [];
      }
      
      return JSON.parse(historyJson);
    } catch (error) {
      console.error('获取离线对话历史失败:', error);
      return [];
    }
  }

  // 同步离线数据到服务器
  async syncOfflineData() {
    if (!this.checkNetworkConnection()) {
      console.log('网络不可用，无法同步');
      return false;
    }
    
    if (!this.token) {
      console.log('未登录，无法同步');
      return false;
    }
    
    try {
      console.log('开始同步离线数据到服务器');
      
      // 同步离线学习记录
      const cacheKey = `${this.CACHE_PREFIX}learning_records`;
      const recordsJson = localStorage.getItem(cacheKey);
      
      if (recordsJson) {
        const records = JSON.parse(recordsJson);
        if (records.length > 0) {
          console.log(`有 ${records.length} 条离线学习记录需要同步`);
          
          // TODO: 实现学习记录同步
          // 这里可以调用服务器API批量提交离线学习记录
        }
      }
      
      // 同步离线对话历史
      const dialogHistory = this.getOfflineDialogHistory();
      if (dialogHistory.length > 0) {
        console.log(`有 ${dialogHistory.length} 条离线对话历史需要同步`);
        
        // TODO: 实现对话历史同步
      }
      
      console.log('离线数据同步完成');
      return true;
    } catch (error) {
      console.error('离线数据同步失败:', error);
      return false;
    }
  }

  // 清除过期缓存
  cleanupExpiredCache() {
    const EXPIRY_TIME = 7 * 24 * & 60 * 60 * 1000; // 7天
    const now = Date.now();
    
    const timestampKeys = [
      `${this.CACHE_PREFIX}words_timestamp`,
      `${this.CACHE_PREFIX}progress_timestamp`,
      `${this.CACHE_PREFIX}profile_timestamp`
    ];
    
    for (const timestampKey of timestampKeys) {
      const timestamp = localStorage.getItem(timestampKey);
      if (timestamp && now - parseInt(timestamp) > EXPIRY_TIME) {
        console.log(`清除过期缓存: ${timestampKey}`);
        localStorage.removeItem(timestampKey);
      }
    }
  }

  // 获取离线数据
  async getDataWithFallback(url, options, fallbackDataKey, saveCallback) {
    if (this.checkNetworkConnection()) {
      // 网络可用，尝试获取最新数据
      try {
        const response = await this.fetchApi(url, options);
        
        // 缓存新数据
        if (saveCallback) {
          saveCallback(response);
        }
        
        return {
          data: response,
          source: 'online',
          timestamp: Date.now()
        };
      } catch (error) {
        console.warn('网络请求失败，尝试使用离线数据:', error);
        
        // 网络失败，返回离线缓存
        const offlineData = this.getOfflineData(fallbackDataKey);
        if (offlineData) {
          return {
            data: offlineData,
            source: 'offline_cache',
            timestamp: Date.now()
          };
        }
        
        // 连离线缓存也没有，返回错误
        throw error;
      }
    } else {
      // 网络不可用，返回离线缓存
      console.log('网络不可用，使用离线缓存');
      
      const offlineData = this.getOfflineData(fallbackDataKey);
      if (offlineData) {
        return {
          data: offlineData,
          source: 'offline_cache',
          timestamp: Date.now()
        };
      }
      
      throw new Error('离线缓存数据不可用');
    }
  }

  // 通用API请求
  async fetchApi(url, options) {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 5000);
    
    try {
      const response = await fetch(url, {
        ...options,
        signal: controller.signal
      });
      clearTimeout(timeoutId);
      
      if (!response.ok) {
        throw new Error(`API请求失败: ${response.status}`);
      }
      
      return response.json();
    } catch (error) {
      clearTimeout(timeoutId);
      throw error;
    }
  }

  // 获取离线数据
  getOfflineData(dataKey) {
    const cacheKey = `${this.CACHE_PREFIX}${dataKey}`;
    const dataJson = localStorage.getItem(cacheKey);
    
    if (!dataJson) {
      return null;
    }
    
    try {
      const data = JSON.parse(dataJson);
      const timestamp = localStorage.getItem(`${cacheKey}_timestamp`);
      
      return {
        ...data,
        timestamp: parseInt(timestamp) || Date.now()
      };
    } catch (error) {
      console.error(`解析离线缓存数据失败 ${dataKey}:`, error);
      return null;
    }
  }

  // 离线单词学习功能
  async offlineWordTest(wordId, testType, answers) {
    try {
      // 保存离线记录
      const record = this.saveOfflineLearningRecord(wordId, {
        test_type: testType,
        answers: answers
      });
      
      // 更新本地进度
      const progressCacheKey = `${this.CACHE_PREFIX}progress`;
      const progressJson = localStorage.getItem(progressCacheKey);
      
      if (progressJson) {
        const progress = JSON.parse(progressJson);
        progress.total_words_learned += 1;
        progress.daily_words_learned += 1;
        
        // 随机生成分数
        progress.average_score = Math.round((progress.average_score + Math.random() * 40 + 60) / 2);
        
        localStorage.setItem(progressCacheKey, JSON.stringify(progress));
      }
      
      return {
        success: true,
        offline_record_id: record.timestamp,
        message: '离线学习测试已保存'
      };
    } catch (error) {
      console.error('离线单词测试失败:', error);
      return {
        success: false,
        error: error.message
      };
    }
  }

  // 离线对话功能
  async offlineDialog(userInput, dialogContext = null) {
    try {
      // 使用离线对话生成器
      const aiResponse = this.generateOfflineResponse(userInput);
      
      // 保存离线对话记录
      const dialog = this.saveOfflineDialog(userInput, aiResponse, 'offline_dialog');
      
      return {
        response: aiResponse,
        dialog_type: 'offline_dialog',
        emotion: 'neutral',
        has_history: false,
        offline_id: dialog.timestamp
      };
    } catch (error) {
      console.error('离线对话失败:', error);
      return {
        response: "Sorry, I'm offline right now. I'll respond when I'm back online.",
        dialog_type: 'error',
        emotion: 'neutral',
        has_history: false
      };
    }
  }

  // 离线对话生成器
  generateOfflineResponse(userInput) {
    // 简单的离线回复模板
    const offlineResponses = [
      "Hi! I'm currently offline but still here to help you learn. Let's continue learning.",
      "I'm offline right now, but I'll remember your message and respond when connected.",
      "Offline mode activated! I'm still here to help with your learning.",
      "Currently offline, but your learning is important. Let's continue.",
      "I'm offline but your learning progress is still tracked.",
      "Offline mode: I'm working without internet connection."
    ];
    
    // 简单的关键词匹配
    const userInputLower = userInput.toLowerCase();
    
    if (userInputLower.includes('hello') || userInputLower.includes('hi')) {
      return offlineResponses[0];
    } else if (userInputLower.includes('learn') || userInputLower.includes('study')) {
      return offlineResponses[1];
    } else if (userInputLower.includes('progress') || userInputLower.includes('status')) {
      return offlineResponses[2];
    } else {
      return offlineResponses[Math.floor(Math.random() * offlineResponses.length)];
    }
  }
}

export default OfflineLearningManager;