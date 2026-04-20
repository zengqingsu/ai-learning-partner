// API服务模块
const API_BASE_URL = 'http://localhost:8000';

class ApiService {
  constructor() {
    this.token = null;
    this.userId = null;
    this.username = null;
  }

  setToken(token, userId, username) {
    this.token = token;
    this.userId = userId;
    this.username = username;
  }

  async login(username, password) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/users/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          username,
          password
        })
      });

      if (!response.ok) {
        throw new Error('登录失败');
      }

      const data = await response.json();
      this.setToken(data.token, data.user_id, data.username);
      
      // 保存token到本地存储
      localStorage.setItem('token', data.token);
      localStorage.setItem('user_id', data.user_id);
      localStorage.setItem('username', data.username);
      
      return data;
    } catch (error) {
      console.error('登录失败:', error);
      throw error;
    }
  }

  async register(username, email, password) {
    try {
      const response = await fetch(`${API_BASEUSE_URL}/api/users/register`, {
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

      if (!response.ok) {
        throw new Error('注册失败');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('注册失败:', error);
      throw error;
    }
  }

  async getDailyWords() {
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await fetch(`${API_BASE_URL}/api/words/daily`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      if (!response.ok) {
        throw new Error('获取单词失败');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('获取单词失败:', error);
      throw error;
    }
  }

  async submitWordTest(wordId, testType, answers) {
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await fetch(`${API_BASE_URL}/api/words/test`, {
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

      if (!response.ok) {
        throw new Error('提交测试失败');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('提交测试失败:', error);
      throw error;
    }
  }

  async getLearningProgress() {
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await fetch(`${API_BASE_URL}/api/words/progress`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      if (!response.ok) {
        throw new Error('获取进度失败');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('获取进度失败:', error);
      throw error;
    }
  }

  async aiDialog(inputText) {
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await fetch(`${API_BASE_URL}/api/dialog/learn`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          input: inputText
        })
      });

      if (!response.ok) {
        throw new Error('AI对话失败');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('AI对话失败:', error);
      throw error;
    }
  }

  async getUserProfile() {
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        throw new Error('未登录');
      }

      const response = await fetch(`${API_BASE_URL}/api/users/profile`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });

      if (!response.ok) {
        throw new Error('获取用户信息失败');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('获取用户信息失败:', error);
      throw error;
    }
  }

  async getSystemStats() {
    try {
      const response = await fetch(`${API_BASE_URL}/api/stats`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json'
        }
      });

      if (!response.ok) {
        throw new Error('获取系统统计失败');
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('获取系统统计失败:', error);
      throw error;
    }
  }
}

export default ApiService;