"""
数据库缓存层 - 减少数据库查询次数
"""

from functools import lru_cache
import time
from collections import defaultdict

class DatabaseCache:
    def __init__(self, ttl=300):  # 默认5分钟缓存
        self.cache = {}
        self.ttl = ttl
        self.hits = 0
        self.misses = 0
    
    def get(self, key):
        """获取缓存"""
        if key in self.cache:
            data, timestamp = self.cache[key]
            if time.time() - timestamp < self.ttl:
                self.hits += 1
                return data
            else:
                # 过期删除
                del self.cache[key]
        self.misses += 1
        return None
    
    def set(self, key, value):
        """设置缓存"""
        self.cache[key] = (value, time.time())
    
    def invalidate(self, key):
        """使缓存失效"""
        if key in self.cache:
            del self.cache[key]
    
    def invalidate_prefix(self, prefix):
        """删除指定前缀的所有缓存"""
        keys_to_delete = [k for k in self.cache.keys() if k.startswith(prefix)]
        for key in keys_to_delete:
            del self.cache[key]
    
    def clear(self):
        """清空缓存"""
        self.cache.clear()
    
    def stats(self):
        """获取缓存统计"""
        total = self.hits + self.misses
        hit_rate = (self.hits / total * 100) if total > 0 else 0
        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": f"{hit_rate:.1f}%",
            "size": len(self.cache)
        }

# 全局缓存实例
db_cache = DatabaseCache(ttl=300)