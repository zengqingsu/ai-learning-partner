#!/usr/bin/env python3
"""
更新学习进度获取的脚本
"""

import os
import sys

# 替换文件中的getLearningProgress函数
def update_getLearningProgress():
    file_path = "/root/.openclaw/workspace/ai-learning-partner/frontend/src/services/api_optimized.js"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    # 查找函数开始位置
    start_pos = content.find("async getLearningProgress()")
    if start_pos == -1:
        print("找不到getLearningProgress函数")
        return
    
    # 查找函数结束位置（下一个async函数开始）
    end_pos = content.find("async aiDialog(inputText)", start_pos)
    if end_pos == -1:
        end_pos = content.find("async getUserProfile()", start_pos)
    
    if end_pos == -1:
        print("找不到函数结束位置")
        return
    
    old_function = content[start_pos:end_pos]
    
    # 新的函数代码
    new_function = '''  async getLearningProgress() {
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
'''
    
    # 替换函数
    new_content = content.replace(old_function, new_function)
    
    with open(file_path, 'w') as f:
        f.write(new_content)
    
    print("getLearningProgress函数已更新")

# 更新aiDialog函数
def update_aiDialog():
    file_path = "/root/.openclaw/workspace/ai-learning-partner/frontend/src/services/api_optimized.js"
    
    with open(file_path, 'r') as f:
        content = f.read()
    
    start_pos = content.find("async aiDialog(inputText)")
    if start_pos == -1:
        print("找不到aiDialog函数")
        return
    
    end_pos = content.find("async getUserProfile()", start_pos)
    if end_pos == -1:
        print("找不到函数结束位置")
        return
    
    old_function = content[start_pos:end_pos]
    
    # 新的函数代码
    new_function = '''  async aiDialog(inputText) {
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
'''
    
    new_content = content.replace(old_function, new_function)
    
    with open(file_path, 'w') as f:
        f.write(new_content)
    
    print("aiDialog函数已更新")

if __name__ == "__main__":
    update_getLearningProgress()
    update_aiDialog()
    print("文件更新完成")