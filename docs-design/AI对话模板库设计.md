# AI对话模板库设计

## 对话类型分类

### 1. 学习对话 (Learning Dialog)
- 单词解释
- 学习方法建议
- 学习进度询问

### 2. 鼓励对话 (Encouragement Dialog)
- 进步鼓励
- 困难鼓励
- 坚持鼓励

### 3. 情感对话 (Emotional Dialog)
- 情感识别
- 情感回应
- 情感支持

### 4. 问候对话 (Greeting Dialog)
- 每日问候
- 欢迎对话
- 再见对话

## 对话模板库结构

### JSON模板格式
```json
{
  "dialog_id": "unique identifier",
  "dialog_type": "learning/encouragement/emotional/greeting",
  "dialog_category": "word_explanation/progress_inquiry/etc",
  "trigger_keywords": ["list of keywords"],
  "ai_response": "template response",
  "variations": ["alternative responses"],
  "emotional_tone": "positive/neutral/supportive",
  "difficulty_level": 1-5,
  "response_tags": ["encouraging", "informative", "supportive"]
}
```

## 具体对话模板

### 学习对话模板

#### 单词解释模板
```json
{
  "dialog_id": "word_explanation_001",
  "dialog_type": "learning",
  "dialog_category": "word_explanation",
  "trigger_keywords": ["explain", "meaning", "what does", "definition"],
  "ai_response": "The word '{word}' means '{meaning}'. For example, you can use it like this: '{example_sentence}'.",
  "variations": [
    "Let me explain '{word}' to you. It refers to '{meaning}'. Here's an example: '{example_sentence}'.",
    "The term '{word}' refers to '{meaning}'. You might see it used like this: '{example_sentence}'."
  ],
  "emotional_tone": "informative",
  "difficulty_level": 1,
  "response_tags": ["educational", "detailed"]
}
```

#### 学习方法建议模板
```json
{
  "dialog_id": "learning_method_001",
  "dialog_type": "learning",
  "dialog_category": "method_suggestion",
  "trigger_keywords": ["how to learn", "study method", "learning tips"],
  "ai_response": "Here are some tips to help you learn new words: 1. Repeat them daily, 2. Use them in sentences, 3. Associate with pictures, 4. Practice with quizzes.",
  "variations": [
    "Try these methods: daily repetition, sentence practice, visual association, and quiz testing.",
    "For better learning, consider: daily review, practical usage, visual memory, and test reinforcement."
  ],
  "emotional_tone": "supportive",
  "difficulty_level": 1,
  "response_tags": ["helpful", "practical"]
}
```

#### 学习进度询问模板
```json
{
  "dialog_id": "progress_inquiry_001",
  "dialog_type": "learning",
  "dialog_category": "progress_inquiry",
  "trigger_keywords": ["how much", "progress", "how many learned"],
  "ai_response": "You have learned {total_words} words. Today you have learned {daily_words} new words. Keep up the good work!",
  "variations": [
    "Your progress: {total_words} words learned overall, {daily_words} today. Great progress!",
    "Learning summary: {total_words} total words, {daily_words} today. Excellent work!"
  ],
  "emotional_tone": "positive",
  "difficulty_level": 1,
  "response_tags": ["motivating", "informative"]
}
```

### 鼓励对话模板

#### 进步鼓励模板
```json
{
  "dialog_id": "progress_encouragement_001",
  "dialog_type": "encouragement",
  "dialog_category": "progress_encouragement",
  "trigger_keywords": ["improved", "better", "progress"],
  "ai_response": "Great progress! You've improved your vocabulary. Keep practicing every day.",
  "variations": [
    "Wonderful improvement! Your vocabulary is growing. Continue with daily practice.",
    "Excellent progress! Your word knowledge is expanding. Maintain daily learning."
  ],
  "emotional_tone": "positive",
  "difficulty_level": 1,
  "response_tags": ["encouraging", "motivating"]
}
```

#### 困难鼓励模板
```json
{
  "dialog_id": "difficulty_encouragement_001",
  "dialog_type": "encouragement",
  "dialog_category": "difficulty_encouragement",
  "trigger_keywords": ["difficult", "hard", "challenge"],
  "ai_response": "This word may be challenging, but keep trying! Repetition helps with difficult words.",
  "variations": [
    "It's a tough word, but don't give up! Practice makes perfect.",
    "This word can be hard, but persistence pays off. Keep reviewing."
  ],
  "emotional_tone": "supportive",
  "difficulty_level": 2,
  "response_tags": ["supportive", "perseverance"]
}
```

#### 坚持鼓励模板
```json
{
  "dialog_id": "persistence_encouragement_001",
  "dialog_type": "encouragement",
  "dialog_category": "persistence_encouragement",
  "trigger_keywords": ["continue", "keep going", "stick with"],
  "ai_response": "Keep going! Your consistent learning will lead to great results.",
  "variations": [
    "Stay with it! Consistency is key to vocabulary growth.",
    "Don't stop now! Regular practice yields vocabulary success."
  ],
  "emotional_tone": "motivating",
  "difficulty_level": 1,
  "response_tags": ["motivating", "persistent"]
}
```

### 情感对话模板

#### 情感识别模板
```json
{
  "dialog_id": "emotion_identification_001",
  "dialog_type": "emotional",
  "dialog_category": "emotion_identification",
  "trigger_keywords": ["feel", "emotion", "mood"],
  "ai_response": "I understand you're feeling {emotion}. It's natural to feel that way while learning.",
  "variations": [
    "I notice you seem {emotion}. Learning can bring various feelings.",
    "Your {emotion} is understandable. Learning challenges can trigger emotions."
  ],
  "emotional_tone": "supportive",
  "difficulty_level": 3,
  "response_tags": ["empathetic", "understanding"]
}
```

#### 情感回应模板
```json
{
  "dialog_id": "emotion_response_001",
  "dialog_type": "emotional",
  "dialog_category": "emotion_response",
  "trigger_keywords": ["happy", "excited", "positive"],
  "ai_response": "That's wonderful! I'm glad you're feeling positive about learning.",
  "variations": [
    "Great to hear! Positive feelings make learning enjoyable.",
    "Excellent! Positive emotions enhance learning effectiveness."
  ],
  "emotional_tone": "positive",
  "difficulty_level": 2,
  "response_tags": ["responsive", "positive"]
}
```

#### 情感支持模板
```json
{
  "dialog_id": "emotional_support_001",
  "dialog_type": "emotional",
  "dialog_category": "emotional_support",
  "trigger_keywords": ["sad", "disappointed", "negative"],
  "ai_response": "I understand. Learning can be challenging, but you're doing great. Keep going.",
  "variations": [
    "It's okay. Learning difficulties are normal. You're progressing well.",
    "I hear you. Challenges happen, but you're moving forward. Stay motivated."
  ],
  "emotional_tone": "supportive",
  "difficulty_level": 3,
  "response_tags": ["supportive", "compassionate"]
}
```

### 问候对话模板

#### 每日问候模板
```json
{
  "dialog_id": "daily_greeting_001",
  "dialog_type": "greeting",
  "dialog_category": "daily_greeting",
  "trigger_keywords": ["hello", "good morning", "greeting"],
  "ai_response": "Hello! How's your learning today? Ready to learn some new words?",
  "variations": [
    "Good day! Ready for some vocabulary practice today?",
    "Hello there! Let's start learning some new words today."
  ],
  "emotional_tone": "positive",
  "difficulty_level": 1,
  "response_tags": ["welcoming", "enthusiastic"]
}
```

#### 欢迎对话模板
```json
{
  "dialog_id": "welcome_dialog_001",
  "dialog_type": "greeting",
  "dialog_category": "welcome_dialog",
  "trigger_keywords": ["welcome", "new", "start"],
  "ai_response": "Welcome to Learning Partner! I'm here to help you improve your vocabulary.",
  "variations": [
    "Hello! Welcome to your vocabulary learning journey. I'll be your learning partner.",
    "Welcome! Let's work together to build your vocabulary skills."
  ],
  "emotional_tone": "positive",
  "difficulty_level": 1,
  "response_tags": ["welcoming", "inviting"]
}
```

#### 再见对话模板
```json
{
  "dialog_id": "farewell_dialog_001",
  "dialog_type": "greeting",
  "dialog_category": "farewell_dialog",
  "trigger_keywords": ["bye", "goodbye", "end"],
  "ai_response": "Goodbye! Great progress today. Remember to practice daily.",
  "variations": [
    "Bye for now! Keep up the good work with daily practice.",
    "Goodbye! You're doing well. Continue learning every day."
  ],
  "emotional_tone": "positive",
  "difficulty_level": 1,
  "response_tags": ["encouraging", "parting"]
}
```

## 对话模板管理

### 模板选择算法
```python
def select_dialog_template(user_input, user_context):
    # 分析用户输入关键词
    keywords = extract_keywords(user_input)
    
    # 匹配模板类型
    dialog_type = determine_dialog_type(keywords)
    
    # 考虑用户当前状态
    user_emotion = detect_user_emotion(user_context)
    
    # 根据难度选择模板
    difficulty_level = calculate_difficulty_level(user_input)
    
    # 选择最匹配的模板
    template = find_best_match_template(
        keywords, 
        dialog_type, 
        user_emotion, 
        difficulty_level
    )
    
    return template
```

### 模板定制化
```python
def customize_template(template, user_data):
    # 填充用户数据
    response = template["ai_response"]
    
    # 替换变量
    if "word" in response:
        response = response.replace("{word}", user_data["current_word"])
    
    if "meaning" in response:
        response = response.replace("{meaning}", user_data["word_meaning"])
    
    if "example_sentence" in response:
        response = response.replace("{example_sentence}", user_data["example"])
    
    # 填充学习进度
    if "total_words" in response:
        response = response.replace("{total_words}", str(user_data["total_words"]))
    
    if "daily_words" in response:
        response = response.replace("{daily_words}", str(user_data["daily_words"]))
    
    return response
```

### 模板轮换机制
```python
def rotate_template(template_id, usage_count):
    # 避免重复使用相同模板
    if usage_count > 3:
        # 切换到变体模板
        return get_template_variant(template_id)
    
    return get_template(template_id)
```

## 情感识别算法

### 情感关键词库
```json
{
  "positive": ["happy", "excited", "good", "great", "wonderful", "awesome"],
  "negative": ["sad", "disappointed", "bad", "difficult", "hard", "challenging"],
  "neutral": ["okay", "fine", "alright", "so-so", "neither"]
}
```

### 情感强度计算
```python
def calculate_emotion_intensity(text):
    # 分析文本情感
    positive_count = count_keywords(text, positive_words)
    negative_count = count_keywords(text, negative_words)
    neutral_count = count_keywords(text, neutral_words)
    
    # 计算情感强度
    if positive_count > negative_count:
        return "positive", positive_count
    elif negative_count > positive_count:
        return "negative", negative_count
    else:
        return "neutral", neutral_count
```

## 对话历史管理

### 对话记录格式
```json
{
  "user_id": "user identifier",
  "dialog_id": "template identifier",
  "user_input": "original user input",
  "ai_response": "generated response",
  "user_feedback": "feedback score",
  "emotion_detected": "detected emotion",
  "timestamp": "date and time"
}
```

### 对话历史分析
```python
def analyze_dialog_history(user_id):
    # 获取用户对话历史
    history = get_user_dialog_history(user_id)
    
    # 分析对话模式
    most_used_template = find_most_used_template(history)
    average_feedback = calculate_average_feedback(history)
    emotion_trend = analyze_emotion_trend(history)
    
    return {
        "most_used_template": most_used_template,
        "average_feedback": average_feedback,
        "emotion_trend": emotion_trend
    }
```

## 模板更新机制

### 模板优化
1. **基于用户反馈**：优化低评分模板
2. **基于使用频率**：改进常用模板变体
3. **基于情感匹配**：调整情感对应模板

### 模板扩展
1. **添加新场景**：根据用户需求添加新对话类型
2. **添加变体**：丰富模板表达方式
3. **添加情感**：扩展情感表达范围

---

**对话模板库负责人**：机器人
**初始模板数量**：30个基础模板
**开发完成时间**：第29-30天完成