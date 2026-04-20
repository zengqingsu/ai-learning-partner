"""
AI对话处理模块
"""

import json
import random
from simple_database import SimpleDatabase

# 对话模板库 - 扩展版
DIALOG_TEMPLATES = {
    'greeting': [
        "Hello! How's your learning today? Ready to learn some new words?",
        "Good day! Ready for some vocabulary practice today?",
        "Hello there! Let's start learning some new words today.",
        "Hi! I'm your learning partner. Let's explore some new words together.",
        "Welcome back! Ready to improve your vocabulary skills?",
        "Hello friend! Ready to learn something new today?"
    ],
    
    'learning_encouragement': [
        "Great progress! You've improved your vocabulary. Keep practicing every day.",
        "Wonderful improvement! Your vocabulary is growing. Continue with daily practice.",
        "Excellent progress! Your word knowledge is expanding. Maintain daily learning.",
        "Fantastic work! Your vocabulary skills are getting better every day.",
        "Awesome! You're making great strides in vocabulary learning.",
        "Impressive! Your learning journey is on the right track.",
        "Keep going! Your dedication to learning is admirable.",
        "You're doing great! Consistency is the key to vocabulary mastery."
    ],
    
    'word_explanation': [
        "The word '{word}' means '{meaning}'. For example, you can use it like this: '{example_sentence}'.",
        "Let me explain '{word}' to you. It refers to '{meaning}'. Here's an example: '{example_sentence}'.",
        "The term '{word}' refers to '{meaning}'. You might see it used like this: '{example_sentence}'.",
        "'{word}' refers to '{meaning}'. Try using it in this context: '{example_sentence}'.",
        "Let me break down '{word}' for you: it means '{meaning}', as shown in '{example_sentence}'.",
        "To understand '{word}', consider its meaning: '{meaning}', like '{example_sentence}'."
    ],
    
    'difficulty_encouragement': [
        "This word may be challenging, but keep trying! Repetition helps with difficult words.",
        "It's a tough word, but don't give up! Practice makes perfect.",
        "This word can be hard, but persistence pays off. Keep reviewing.",
        "Difficult words are opportunities for growth. Take it step by step.",
        "Learning challenging words builds resilience. Keep pushing forward.",
        "Don't worry if it's difficult - with practice, you'll master it.",
        "Every challenging word you learn makes you more confident.",
        "Difficulty is just a temporary obstacle. You'll overcome it."
    ],
    
    'progress_inquiry': [
        "How's your learning progress today?",
        "How many words have you learned today?",
        "Are you ready for some vocabulary practice?",
        "How is your study going today?",
        "What's your learning status for today?",
        "Ready to learn some new words?",
        "How's your vocabulary practice today?"
    ],
    
    'farewell': [
        "Goodbye! Great progress today. Remember to practice daily.",
        "Bye for now! Keep up the good work with daily practice.",
        "Goodbye! You're doing well. Continue learning every day.",
        "See you later! You're making great progress.",
        "Have a great day! Keep practicing those words.",
        "Goodbye! Remember to review what you learned.",
        "Until next time! Keep up the momentum."
    ],
    
    'motivation': [
        "Remember: every word learned is a step towards fluency.",
        "Learning is a journey, not a destination. Enjoy each step.",
        "Consistency is more important than intensity. Keep going daily.",
        "You're building a powerful vocabulary toolbox.",
        "Small daily improvements lead to big changes over time.",
        "Your dedication to learning is inspiring.",
        "Keep going! You're closer to your goals every day."
    ],
    
    'achievement': [
        "Congratulations! You've reached a new milestone.",
        "Well done! Your hard work is paying off.",
        "Bravo! You're achieving great results.",
        "Excellent! You're showing remarkable progress.",
        "Impressive achievement! Keep up the good work.",
        "Great milestone! Celebrate your success.",
        "Wonderful accomplishment! You're making real progress."
    ],
    
    'question': [
        "What words are you finding most useful?",
        "Which vocabulary area do you want to focus on?",
        "What's your favorite way to learn new words?",
        "How do you remember vocabulary best?",
        "Which learning technique works best for you?"
    ],
    
    'recommendation': [
        "I recommend focusing on 5-10 words per day for optimal learning.",
        "Try reviewing words from previous days to reinforce your memory.",
        "Mix different word categories to keep learning interesting.",
        "Practice words in context to improve retention.",
        "Use the words in sentences to understand their practical use."
    ],
    
    'feedback': [
        "Tell me how you feel about your learning journey.",
        "What's been helpful or challenging in your vocabulary practice?",
        "Share your thoughts about our learning system.",
        "Let me know what improvements you'd like to see.",
        "What features would make your learning easier?"
    ]
}

class AIDialog:
    def __init__(self):
        self.templates = DIALOG_TEMPLATES
        self.db = SimpleDatabase()
    
    def generate_response(self, dialog_type, context=None):
        """生成AI回应"""
        templates = self.templates.get(dialog_type, ["I'm here to help you learn!"])
        
        # 随机选择模板
        template = random.choice(templates)
        
        # 如果提供了上下文，替换变量
        if context:
            if 'word' in context and '{word}' in template and context['word']:
                template = template.replace('{word}', str(context['word']))
            if 'meaning' in context and '{meaning}' in template and context['meaning']:
                template = template.replace('{meaning}', str(context['meaning']))
            if 'example_sentence' in context and '{example_sentence}' in template and context['example_sentence']:
                template = template.replace('{example_sentence}', str(context['example_sentence']))
        
        return template
    
    def analyze_input(self, user_input):
        """分析用户输入"""
        # 简单的关键词分析
        keywords = {
            'greeting': ['hello', 'hi', 'good morning', 'good day', 'hey', 'welcome'],
            'learning_encouragement': ['great', 'good', 'improve', 'progress', 'success', 'achievement'],
            'word_explanation': ['explain', 'meaning', 'what does', 'definition', 'define', 'example'],
            'difficulty_encouragement': ['difficult', 'hard', 'challenge', 'tough', 'struggle', 'problem'],
            'progress_inquiry': ['how', 'progress', 'how many', 'ready', 'status', 'update'],
            'farewell': ['bye', 'goodbye', 'end', 'finish', 'stop', 'quit'],
            'motivation': ['motivate', 'encourage', 'inspire', 'motivation', 'keep going'],
            'achievement': ['congratulations', 'well done', 'bravo', 'great', 'achievement'],
            'question': ['question', 'ask', 'query', 'what', 'how', 'which'],
            'recommendation': ['recommend', 'advise', 'suggest', 'tip', 'recommendation'],
            'feedback': ['feedback', 'suggest', 'improvement', 'opinion', 'think']
        }
        
        user_input_lower = user_input.lower()
        for dialog_type, keywords_list in keywords.items():
            for keyword in keywords_list:
                if keyword in user_input_lower:
                    return dialog_type
        
        # 检查中文关键词
        chinese_keywords = {
            'greeting': ['你好', '您好', '哈喽', '早上好'],
            'learning_encouragement': ['好', '棒', '进步', '成功'],
            'word_explanation': ['解释', '意思', '定义', '例句'],
            'difficulty_encouragement': ['难', '困难', '挑战', '难题'],
            'progress_inquiry': ['进度', '如何', '多少', '情况'],
            'farewell': ['再见', '结束', '退出', '拜拜'],
            'motivation': ['鼓励', '激励', '加油', '支持'],
            'achievement': ['恭喜', '成就', '成果', '里程碑'],
            'question': ['问题', '疑问', '想问', '什么'],
            'recommendation': ['建议', '推荐', '建议', '建议'],
            'feedback': ['反馈', '建议', '意见', '想法']
        }
        
        for dialog_type, keywords_list in chinese_keywords.items():
            for keyword in keywords_list:
                if keyword in user_input:
                    return dialog_type
        
        # 基于学习历史的情感回应
        # 这里可以添加更复杂的情感分析逻辑
        
        # 默认返回问候
        return 'greeting'
    
    def get_dialog_history(self, user_id, limit=10):
        """获取对话历史"""
        cursor = self.db.connection.cursor()
        cursor.execute(
            '''SELECT dialog_type, dialog_content, ai_response, emotion_detected, created_at 
               FROM dialog_history 
               WHERE user_id = ? 
               ORDER BY created_at DESC 
               LIMIT ?''',
            (user_id, limit)
        )
        rows = cursor.fetchall()
        
        history = []
        for row in rows:
            history.append({
                'dialog_type': row[0],
                'dialog_content': row[1],
                'ai_response': row[2],
                'emotion_detected': row[3],
                'created_at': row[4]
            })
        
        return history
    
    def update_dialog_history(self, user_id, dialog_content, ai_response, dialog_type, emotion_detected='neutral'):
        """更新对话历史"""
        cursor = self.db.connection.cursor()
        cursor.execute(
            '''INSERT INTO dialog_history (user_id, dialog_type, dialog_content, ai_response, emotion_detected)
               VALUES (?, ?, ?, ?, ?)''',
            (user_id, dialog_type, dialog_content, ai_response, emotion_detected)
        )
        self.db.connection.commit()
        return cursor.lastrowid
    
    def process_dialog(self, user_input, user_context=None):
        """处理对话"""
        dialog_type = self.analyze_input(user_input)
        response = self.generate_response(dialog_type, user_context)
        
        return {
            'response': response,
            'dialog_type': dialog_type
        }
    
    def process_dialog_with_memory(self, user_input, user_id, user_context=None):
        """处理对话（带有记忆功能）"""
        # 获取对话历史
        dialog_history = self.get_dialog_history(user_id)
        
        # 分析输入并添加情感识别
        dialog_type = self.analyze_input(user_input)
        
        # 分析用户情绪
        emotion = self.analyze_emotion(user_input)
        
        # 基于历史调整回复
        if len(dialog_history) > 0:
            # 检查最近对话主题，避免重复
            recent_types = [h['dialog_type'] for h in dialog_history[-3:]]
            if dialog_type in recent_types:
                # 如果是重复的主题，使用不同的模板
                templates = self.templates.get(dialog_type, ["I'm here to help you learn!"])
                # 尝试选择一个新的模板（排除最近使用的）
                used_templates = [h['ai_response'] for h in dialog_history[-3:]]
                available_templates = [t for t in templates if t not in used_templates]
                if available_templates:
                    template = random.choice(available_templates)
                else:
                    template = random.choice(templates)
            else:
                template = random.choice(self.templates.get(dialog_type, ["I'm here to help you learn!"]))
        else:
            template = random.choice(self.templates.get(dialog_type, ["I'm here to help you learn!"]))
        
        # 如果提供了上下文，替换变量
        if user_context:
            if 'word' in user_context and '{word}' in template and user_context['word']:
                template = template.replace('{word}', str(user_context['word']))
            if 'meaning' in user_context and '{meaning}' in template and user_context['meaning']:
                template = template.replace('{meaning}', str(user_context['meaning']))
            if 'example_sentence' in user_context and '{example_sentence}' in template and user_context['example_sentence']:
                template = template.replace('{example_sentence}', str(user_context['example_sentence']))
        
        # 基于情绪调整回复
        if emotion == 'positive':
            template = self.add_positive_encouragement(template)
        elif emotion == 'negative':
            template = self.add_supportive_words(template)
        
        # 更新对话历史
        dialog_id = self.update_dialog_history(user_id, user_input, template, dialog_type, emotion)
        
        return {
            'response': template,
            'dialog_type': dialog_type,
            'emotion': emotion,
            'has_history': len(dialog_history) > 0,
            'dialog_id': dialog_id
        }
    
    def analyze_emotion(self, user_input):
        """分析用户情绪"""
        positive_words = ['good', 'great', 'happy', 'love', 'excellent', 'perfect', 'awesome', 'fantastic', 'amazing', 'wonderful',
                         '棒', '好', '喜欢', '爱', '完美', '开心', '高兴', '美妙', '很棒']
        
        negative_words = ['difficult', 'hard', 'bad', 'sad', 'angry', 'upset', 'frustrated', 'dislike', 'problem', 'worry',
                         '难', '困难', '糟糕', '伤心', '生气', '烦躁', '不喜欢', '问题', '担心']
        
        user_input_lower = user_input.lower()
        
        positive_count = sum(word in user_input_lower for word in positive_words)
        negative_count = sum(word in user_input_lower for word in negative_words)
        
        if positive_count > negative_count:
            return 'positive'
        elif negative_count > positive_count:
            return 'negative'
        else:
            return 'neutral'
    
    def add_positive_encouragement(self, response):
        """为积极情绪添加额外鼓励"""
        encouragement = [
            "That's wonderful!",
            "Excellent attitude!",
            "Great to hear that!",
            "That's fantastic!",
            "Awesome mindset!"
        ]
        
        if random.random() > 0.7:  # 70%的概率添加额外鼓励
            return f"{random.choice(encouragement)} {response}"
        return response
    
    def add_supportive_words(self, response):
        """为消极情绪添加支持性话语"""
        support = [
            "Don't worry, I'm here to help.",
            "Let's work through this together.",
            "It's okay to feel challenged.",
            "We'll figure it out together.",
            "Every learner faces challenges."
        ]
        
        if random.random() > 0.7:  # 70%的概率添加支持性话语
            return f"{random.choice(support)} {response}"
        return response