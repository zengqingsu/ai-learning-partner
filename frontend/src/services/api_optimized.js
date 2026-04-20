// API服务模块 - 优化版本（支持离线模式）
const API_BASE_URL = 'http://localhost:8000';
const CACHE_EXPIRY_TIME = 300000; // 缓存过期时间：5分钟

class ApiService {
  constructor() {
    this.token = null;
    this.userId = null;
    this.username = null;
    this.cache = new Map(); // 内存缓存
    
    // 离线学习管理器
    import('./offline_manager').then(module => {
      this.offlineManager = module.default;
      this.offlineManager.initOfflineCache();
    });
  }

  // 缓存管理方法
  getCacheKey(endpoint, params = null) {
    const key = params ? `${endpoint}_${JSON.stringify(params)}` : endpoint;
    return key;
  }

  setCache(key, data) {
    this.cache.set(key, {
      data,
      timestamp: Date.now()
    });
  }

  getCache(key) {
    const cacheItem = this.cache.get(key);
    if (cacheItem && Date.now() - cacheItem.timestamp < CACHE_EXPIRY_TIME) {
      return cacheItem.data;
    }
    return null;
  }

  // 请求优化：添加超时和重试
  async fetchWithTimeout(url, options = {}, timeout = 5000) {
    const controller = new AbortController();
    const id = setTimeout(() => controller.abort(), timeout);
    
    try {
      const response = await fetch(url, {
        ...options,
        signal: controller.signal
      });
      clearTimeout(id);
      
      if (!response.ok) {
        throw new Error(`请求失败: ${response.status}`);
      }
      
      return response.json();
    } catch (error) {
      clearTimeout(id);
      if (error.name === 'AbortError') {
        throw new Error('请求超时');
      }
      throw error;
    }
  }

  // 优化：并行请求和缓存
  async fetchParallel(endpoints) {
    const requests = endpoints.map(endpoint => this.fetchWithTimeout(endpoint.url, endpoint.options));
    return Promise.all(requests);
  }

  setToken(token, userId, username) {
    this.token = token;
    this.userId = userId;
    this.username = username;
  }

  async login(username, password) {
    try {
      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/users/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          username,
          password
        })
      });

      const data = response;
      this.setToken(data.token, data.user_id, data.username);
      
      // 保存token到本地存储
      localStorage.setItem('token', data.token);
      localStorage.setItem('user_id', data.user_id);
      localStorage.setItem('username', data.username);
      
      // 清除旧缓存
      this.cache.clear();
      
      return data;
    } catch (error) {
      console.error('登录失败:', error);
      throw error;
    }
  }

  async register(username, email, password) {
    try {
      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/users/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          username,
          email,
          password
        })
      });

      return response;
    } catch (error) {
      console.error('注册失败:', error);
      throw error;
    }
  }

  async getDailyWords() {
    const cacheKey = this.getCacheKey('dailyWords');
    const cachedData = this.getCache(cacheKey);
    
    if (cachedData) {
      return cachedData;
    }
    
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/words/daily`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      this.setCache(cacheKey, response);
      
      // 缓存离线数据
      if (this.offlineManager) {
        this.offlineManager.cacheWords(response);
      }
      
      return response;
    } catch (error) {
      console.error('获取单词失败:', error);
      
      // 尝试离线模式
      if (this.offlineManager) {
        const offlineWords = this.offlineManager.getCachedWords();
        if (offlineWords) {
          return offlineWords;
        }
      }
      
      throw error;
    }
  }

  async submitWordTest(wordId, testType, answers) {
    try {
      const token = localStorage.getItem('token');
      
      if (!token) {
        throw new Error('未登录');
      }
      
      if (!navigator.onLine && this.offlineManager) {
        // 离线模式
        return this.offlineManager.offlineWordTest(wordId, testType, answers);
      }

      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/words/test`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          word_id: wordId,
          test_type: testType,
          answers: answers
        })
      });

      return response;
    } catch (error) {
      console.error('提交测试失败:', error);
      
      // 尝试离线模式
      if (this.offlineManager) {
        return this.offlineManager.offlineWordTest(wordId, testType, answers);
      }
      
      throw error;
    }
  }

    async getLearningProgress() {
    const cacheKey = this.getCacheKey('learningProgress');
    const cachedData = this.getCache(cacheKey);
    
    if (cachedData) {
      return cachedData;
    }
    
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/words/progress`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      this.setCache(cacheKey, response);
      
      // 缓存离线数据
      if (this.offlineManager) {
        this.offlineManager.cacheProgress(response);
      }
      
      return response;
    } catch (error) {
      console.error('获取进度失败:', error);
      
      // 尝试离线模式
      if (this.offlineManager) {
        const offlineProgress = this.offlineManager.getCachedProgress();
        if (offlineProgress) {
          return offlineProgress;
        }
      }
      
      throw error;
    }
  }
  async aiDialog(inputText) {
    try {
      const token = localStorage.getItem('token');
      
      if (!token) {
        throw new Error('未登录');
      }
      
      if (!navigator.onLine && this.offlineManager) {
        // 离线模式
        return this.offlineManager.offlineDialog(inputText);
      }

      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/dialog/learn`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          input: inputText
        })
      });

      return response;
    } catch (error) {
      console.error('AI对话失败:', error);
      
      // 尝试离线模式
      if (this.offlineManager) {
        return this.offlineManager.offlineDialog(inputText);
      }
      
      throw error;
    }
  }
async getUserProfile() {
    const cacheKey = this.getCacheKey('userProfile');
    const cachedData = this.getCache(cacheKey);
    
    if (cachedData) {
      return cachedData;
    }
    
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/users/profile`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      this.setCache(cacheKey, response);
      return response;
    } catch (error) {
      console.error('获取用户信息失败:', error);
      throw error;
    }
  }

  async getSystemStats() {
    const cacheKey = this.getCacheKey('systemStats');
    const cachedData = this.getCache(cacheKey);
    
    if (cachedData) {
      return cachedData;
    }
    
    try {
      const response = await this.fetchWithTimeout(`${API_BASE_URL}/api/stats`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json'
        }
      });

      this.setCache(cacheKey, response);
      return response;
    } catch (error) {
      console.error('获取系统统计失败:', error);
      throw error;
    }
  }

  // 批量请求优化：同时获取多个数据
  async getDashboardData() {
    const token = localStorage.getItem('token');
    if (!token) {
      throw new Error('未登录');
    }
    
    try {
      const endpoints = [
        {
          url: `${API_BASE_URL}/api/words/daily`,
          options: {
            method: 'GET',
            headers: {
              'Authorization': `Bearer ${token}`,
              'Content-Type': 'application/json'
            }
          }
        },
        {
          url: `${API_BASE_URL}/api/words/progress`,
          options: {
            method: 'GET',
            headers: {
              'Authorization': `Bearer ${token}`,
              'Content-Type': 'application/json'
            }
          }
        }
      ];
      
      const [wordsResponse, progressResponse] = await this.fetchParallel(endpoints);
      
      return {
        words: wordsResponse,
        progress: progressResponse
      };
    } catch (error) {
      console.error('批量获取Dashboard数据失败:', error);
      throw error;
    }
  }
}

export default ApiService;