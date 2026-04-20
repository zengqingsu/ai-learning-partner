import React, useState from 'react';

function WordCard({ word }) {
  const [notes, setNotes] = useState('');
  
  return (
    <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-200">
      <div className="flex justify-between items-start">
        <div>
          <h3 className="text-2xl font-bold text-blue-600">{word.word}</h3>
          <p className="text-gray-500 mt-1">{word.pronunciation}</p>
        </div>
        
        <div className="text-sm">
          <span className="bg-blue-100 text-blue-700 px-3 py-1 rounded">
            难度：{word.difficulty_level}
          </span>
        </div>
      </div>
      
      <div className="mt-4">
        <p className="text-lg font-semibold text-gray-800">{word.meaning}</p>
      </div>
      
      <div className="mt-4 p-3 bg-gray-100 rounded-lg">
        <p className="text-gray-700 italic">{word.example_sentence}</p>
        <p className="text-gray-500 mt-1">{word.translation}</p>
      </div>
      
      <div className="mt-4">
        <label className="text-gray-700">笔记</label>
        <textarea
          value={notes}
          onChange={(e) => setNotes(e.target.value)}
          className="w-full mt-2 p-3 border border-gray-300 rounded-lg"
          rows="2"
          placeholder="写下你的笔记..."
        />
      </div>
      
      <div className="mt-6 flex justify-between">
        <button
          className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600"
        >
          播放发音
        </button>
        
        <button
          className="px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600"
        >
          学习完成
        </button>
      </div>
    </div>
  );
}

export default WordCard;