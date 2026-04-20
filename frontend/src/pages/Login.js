import React, useState, useEffect from 'react';
import ApiService from '../services/api';

function Login() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [email, setEmail] = useState('');
  const [isLoginMode, setIsLoginMode] = useState(true);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);

  const apiService = new ApiService();

  const handleLogin = async () => {
    setLoading(true);
    setError(null);
    setSuccess(null);
    
    try {
      const result = await apiService.login(username, password);
      localStorage.setItem('token', result.token);
      localStorage.setItem('user_id', result.user_id);
      localStorage.setItem('username', result.username);
      localStorage.setItem('email', result.email);
      
      setSuccess('登录成功！即将跳转到Dashboard...');
      
      // 等待2秒后跳转
      setTimeout(() => {
        window.location.href = '/dashboard';
      }, 2000);
    } catch (error) {
      setError('登录失败：' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const handleRegister = async () => {
    setLoading(true);
    setError(null);
    setSuccess(null);
    
    try {
      const result = await apiService.register(username, email, password);
      setSuccess('注册成功！请使用新账号登录...');
      
      // 切换为登录模式
      setIsLoginMode(true);
    } catch (error) {
      setError('注册失败：' + error.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center p-8">
      <div className="max-w-md w-full bg-white rounded-xl shadow-lg p-8 border border-gray-200">
        <div className="text-center mb-8">
          <h1 className="text-2xl font-bold text-gray-800">AI Learning Partner</h1>
          <p className="text-gray-500 mt-2">你的智能学习伙伴</p>
        </div>
        
        <div className="mb-6">
          <div className="flex mb-4">
            <button 
              onClick={() => setIsLoginMode(true)}
              className={`w-1/2 p-3 font-semibold rounded-lg ${isLoginMode ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-700'}`}
            >
              登录
            </button>
            <button 
              onClick={() => setIsLoginMode(false)}
              className={`w-1/2 p-3 font-semibold rounded-lg ${!isLoginMode ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-700'}`}
            >
              注册
            </button>
          </div>
          
          {error && (
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
              {error}
            </div>
          )}
          
          {success && (
            <div className="bg-green-100 border border-green-400 text-green-700 px-4 py-3 rounded mb-4">
              {success}
            </div>
          )}
          
          {isLoginMode ? (
            <div className="space-y-4">
              <div>
                <label className="block text-gray-700 font-medium mb-2">用户名</label>
                <input
                  type="text"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                  placeholder="输入用户名"
                />
              </div>
              <div>
                <label className="block text-gray-700 font-medium mb-2">密码</label>
                <input
                  type="password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                  placeholder="输入密码"
                />
              </div>
              <button
                onClick={handleLogin}
                disabled={loading}
                className="w-full bg-blue-500 text-white p-3 rounded-lg font-semibold hover:bg-blue-600 disabled:bg-blue-300 disabled:cursor-not-allowed transition"
              >
                {loading ? '正在登录...' : '登录'}
              </button>
            </div>
          ) : (
            <div className="space-y-4">
              <div>
                <label className="block text-gray-700 font-medium mb-2">用户名</label>
                <input
                  type="text"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                  placeholder="输入用户名"
                />
              </div>
              <div>
                <label className="block text-gray-700 font-medium mb-2">邮箱</label>
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                  placeholder="输入邮箱地址"
                />
              </div>
              <div>
                <label className="block text-gray-700 font-medium mb-2">密码</label>
                <input
                  type="password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-blue-500"
                  placeholder="输入密码"
                />
              </div>
              <button
                onClick={handleRegister}
                disabled={loading}
                className="w-full bg-green-500 text-white p-3 rounded-lg font-semibold hover:bg-green-600 disabled:bg-green-300 disabled:cursor-not-allowed transition"
              >
                {loading ? '正在注册...' : '注册'}
              </button>
            </div>
          )}
        </div>
        
        <div className="text-center text-gray-500 text-sm">
          <p className="mb-2">测试账号：testuser / password123</p>
          <p>忘记密码？请重新注册新账号</p>
        </div>
        
        <div className="mt-6">
          <button
            onClick={() => window.location.href = '/dashboard'}
            className="w-full bg-gray-200 text-gray-700 p-3 rounded-lg font-semibold hover:bg-gray-300 transition"
          >
            跳过登录（使用测试功能）
          </button>
        </div>
      </div>
      
      {/* 项目信息 */}
      <div className="mt-8 text-center">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-white p-4 rounded-lg shadow border border-gray-200">
            <div className="text-blue-500 font-bold text-lg mb-2">单词学习</div>
            <p className="text-gray-600">每天推送新单词，智能记忆测试</p>
          </div>
          <div className="bg-white p-4 rounded-lg shadow border border-gray-200">
            <div className="text-green-500 font-bold text-lg mb-2">AI对话</div>
            <p className="text-gray-600">智能学习伙伴，陪伴式学习体验</p>
          </div>
          <div className="bg-white p-4 rounded-lg shadow border border-gray-200">
            <div className="text-purple-500 font-bold text-lg mb-2">进度追踪</div>
            <p className="text-gray-600">学习进度可视化，个性化反馈</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Login;