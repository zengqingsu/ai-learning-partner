import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './App.css';

// 页面组件
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import WordLearning from './pages/WordLearning';
import WordTest from './pages/WordTest';
import Progress from './pages/Progress';

function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<Login />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/learning" element={<WordLearning />} />
          <Route path="/test" element={<WordTest />} />
          <Route path="/progress" element={<Progress />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;