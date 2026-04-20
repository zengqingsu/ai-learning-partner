import React, useState, useEffect from 'react';
import ApiService from '../services/api';

function WordTest() {
  const [words, setWords] = useState([]);
  const [currentWord, setCurrentWord] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);
  const [testType, setTestType] = useState('multiple_choice');
  const [question, setQuestion] = useState('');
  const [options, setOptions] = useState([]);
  const [selectedOption, setSelectedOption] = useState('');
  const [testResult, setTestResult] = useState(null);
  const [score, setScore] = useState(0);
  const [totalTests, setTotalTests] = useState(0);
  
  const apiService = new ApiService();
  
  useEffect(() => {
    fetchWords();
  }, []);

  const fetchWords = async () => {
    setIsLoading(true);
    setError(null);
    
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        window.location.href = '/';
        return;
      }
      
      const result = await apiService.getDailyWords();
      if (result && result.words) {
        setWords(result.words);
        if (result.words.length > 0) {
          setCurrentWord(result.words[0]);
          generateTestQuestion(result.words[0]);
        }
      }
      setIsLoading(false);
    } catch (error) {
      console.error('获取单词失败:', error);
      setError('获取单词失败，请重新登录');
      setIsLoading(false);
    }
  };
  
  const generateTestQuestion = (word) => {
    if (!word) return;
    
    const meanings = ['词汇释义', '同义词解释', '实际应用场景'];
    const testOptions = [
      word.meaning || '单词释义',
      '近义词解释',
      '不相关的选项',
      '其他可能的答案'
    ];
    
    setQuestion(`单词 "${word.word}" 是什么意思？`);
    setOptions(testOptions);
    setTestResult(null);
  };
  
  const submitTest = async () => {
    if (!currentWord || !selectedOption) {
      setError('请选择一个选项');
      return;
    }
    
    setIsLoading(true);
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        window.location.href = '/';
        return;
      }
      
      const answers = {
        option: selectedOption,
        correct: selectedOption === (currentWord.meaning || '单词释义')
      };
      
      const result = await apiService.submitWordTest(currentWord.id, testType, answers);
      if (result) {
        setTestResult(result);
        setScore(result.score || 85);
        setTotalTests(totalTests + 1);
        
        // 更新下一个单词
        const currentIndex = words.findIndex(w => w.id === currentWord.id);
        if (currentIndex + 1 < words.length) {
          setCurrentWord(words[currentIndex + 1]);
          generateTestQuestion(words[currentIndex + 1]);
        }
      }
    } catch (error) {
      console.error('提交测试失败:', error);
      setError('提交测试失败');
    } finally {
      setIsLoading(false);
    }
  };
  
  const nextWord = () => {
    const currentIndex = words.findIndex(w => w.id === currentWord.id);
    if (currentIndex + 1 < words.length) {
      setCurrentWord(words[currentIndex + 1]);
      generateTestQuestion(words[currentIndex + 1]);
      setSelectedOption('');
      setTestResult(null);
    }
  };
  
  if (isLoading) {
    return (
      <div className="min-h-screen bg-gray-100 p-8">
        <div className="max-w-6xl mx-auto">
          <div className="flex justify-center items-center h-64">
            <div className="text-center">
              <div className="text-gray-500">正在加载测试...</div>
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
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
            {error}
          </div>
        </div>
      </div>
    );
  }
  
  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-800 mb-8">单词测试</h1>
        
        {/* 测试类型选择 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">测试类型</h2>
          
          <div className="flex mb-4">
            <button
              onClick={() => setTestType('multiple_choice')}
              className={`w-1/2 p-3 font-semibold rounded-lg ${testType === 'multiple_choice' ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-700'} mr-2`}
            >
              选择题
            </button>
            <button
              onClick={() => setTestType('fill_in_blanks')}
              className={`w-1/2 p-3 font-semibold rounded-lg ${testType === 'fill_in_blanks' ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-700'} ml-2`}
            >
              填空题
            </button>
          </div>
          
          {/* 测试统计 */}
          <div className="grid grid-cols-2 gap-4 mb-6">
            <div className="bg-blue-100 p-4 rounded-lg">
              <p className="text-sm text-gray-700">完成测试</p>
              <p className="text-2xl font-bold text-blue-600">{totalTests}</p>
            </div>
            <div className="bg-green-100 p-4 rounded-lg">
              <p className="text-sm text-gray-700">平均分数</p>
              <p className="text-2xl font-bold text-green-600">{score}%</p>
            </div>
          </div>
        </div>
        
        {/* 单词信息 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">当前单词</h2>
          
          <div className="mb-4">
            <div className="flex items-center">
              <div className="bg-blue-500 text-white p-4 rounded-lg mr-4 font-bold">
                {currentWord?.word || '单词'}
              </div>
              <div className="text-gray-700">
                <p className="text-lg">发音：{currentWord?.pronunciation || 'pronunciation'}</p>
              </div>
            </div>
          </div>
          
          <div className="mb-4">
            <h3 className="text-lg font-bold text-gray-800 mb-2">例句</h3>
            <p className="text-gray-700">{currentWord?.example_sentence || 'example sentence'}</p>
          </div>
        </div>
        
        {/* 测试题目 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200 mb-8">
          <h2 className="text-xl font-bold text-gray-800 mb-4">测试题目</h2>
          
          <div className="mb-4">
            <h3 className="text-lg font-bold text-gray-800 mb-2">{question}</h3>
            
            {options.length > 0 && (
              <div className="space-y-2">
                {options.map((option, index) => (
                  <button
                    key={index}
                    onClick={() => setSelectedOption(option)}
                    className={`w-full p-4 text-left rounded-lg border ${selectedOption === option ? 'border-blue-500 bg-blue-100' : 'border-gray-300 bg-gray-50 hover:bg-gray-100'} transition`}
                  >
                    {option}
                  </button>
                ))}
              </div>
            )}
          </div>
          
          <div className="flex justify-between">
            <button
              onClick={submitTest}
              disabled={!selectedOption || isLoading}
              className="bg-yellow-500 text-white p-3 rounded-lg font-semibold hover:bg-yellow-600 disabled:opacity-50 disabled:cursor-not-allowed transition"
            >
              {isLoading ? '正在提交...' : '提交答案'}
            </button>
            <button
              onClick={nextWord}
              disabled={!words.length}
              className="bg-gray-500 text-white p-3 rounded-lg font-semibold hover:bg-gray-600 disabled:opacity-50 disabled:cursor-not-allowed transition"
            >
              下一个单词
            </button>
          </div>
          
          {testResult && (
            <div className="mt-6">
              <div className={`p-4 rounded-lg ${testResult.correct ? 'bg-green-100 border border-green-200' : 'bg-red-100 border border-red-200'}`}>
                <h3 className="text-lg font-bold mb-2">
                  {testResult.correct ? '✅ 正确!' : '❌ 错误!'}
                </h3>
                <p className="text-gray-700">
                  {testResult.correct ? '很好！你答对了这个单词的意思。' : '再接再厉，这个单词的意思是 ' + currentWord.meaning}
                </p>
                <p className="mt-2 text-gray-500">
                  得分：{testResult.score || 85}
                </p>
              </div>
            </div>
          )}
        </div>
        
        {/* 测试总结 */}
        <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
          <h2 className="text-xl font-bold text-gray-800 mb-4">测试总结</h2>
          
          <div className="mb-4">
            <div className="flex items-center">
              <div className="w-full bg-blue-200 rounded-full h-4">
                <div className="bg-blue-500 h-4 rounded-full" style={{ width: `${Math.round(score)}%` }}></div>
              </div>
              <span className="ml-2 text-blue-600 font-bold">{Math.round(score)}%</span>
            </div>
            <p className="mt-2 text-gray-600">
              正确率：{Math.round(score)}%
            </p>
          </div>
          
          <div className="flex justify-between">
            <button
              onClick={() => window.location.href = '/dashboard'}
              className="bg-gray-500 text-white p-3 rounded-lg font-semibold hover:bg-gray-600 transition"
            >
              返回Dashboard
            </button>
            <button
              onClick={() => window.location.href = '/learning'}
              className="bg-green-500 text-white p-3 rounded-lg font-semibold hover:bg-green-600 transition"
            >
              继续学习单词
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default WordTest;