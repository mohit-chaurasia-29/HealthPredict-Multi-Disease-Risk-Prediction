import os

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

# 1. Tailwind Configs
write_file('frontend/tailwind.config.js', """
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
""")

write_file('frontend/postcss.config.js', """
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
""")

write_file('frontend/index.html', """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Multi-Disease Prediction System</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
""")

write_file('frontend/vite.config.js', """
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
})
""")

# 2. Source Files
write_file('frontend/src/main.jsx', """
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
""")

write_file('frontend/src/index.css', """
@tailwind base;
@tailwind components;
@tailwind utilities;

body {
  background-color: #f3f4f6;
  color: #1f2937;
}
""")

write_file('frontend/src/api.js', """
import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000',
});

export const getHealth = () => api.get('/health');
export const getMetrics = () => api.get('/metrics');
export const predictHeart = (data) => api.post('/predict/heart', data);
export const predictDiabetes = (data) => api.post('/predict/diabetes', data);
export const predictCKD = (data) => api.post('/predict/ckd', data);
""")

write_file('frontend/src/App.jsx', """
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home';
import Predict from './pages/Predict';
import Metrics from './pages/Metrics';
import History from './pages/History';
import About from './pages/About';
import { Activity, Heart, Droplet, Stethoscope, BarChart2, Clock, Info } from 'lucide-react';

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen flex flex-col md:flex-row">
        {/* Sidebar */}
        <nav className="w-full md:w-64 bg-white shadow-lg flex flex-col">
          <div className="p-4 border-b text-center font-bold text-xl text-blue-600 flex items-center justify-center gap-2">
            <Activity /> HealthPredict
          </div>
          <div className="flex-1 p-4 space-y-2">
            <Link to="/" className="flex items-center gap-2 p-2 hover:bg-blue-50 rounded text-gray-700 font-medium"> <Stethoscope size={20}/> Overview </Link>
            <div className="text-sm font-semibold text-gray-400 uppercase mt-4 mb-2">Predictions</div>
            <Link to="/predict/heart" className="flex items-center gap-2 p-2 hover:bg-blue-50 rounded text-gray-700 font-medium"> <Heart size={20}/> Heart Disease </Link>
            <Link to="/predict/diabetes" className="flex items-center gap-2 p-2 hover:bg-blue-50 rounded text-gray-700 font-medium"> <Activity size={20}/> Diabetes </Link>
            <Link to="/predict/ckd" className="flex items-center gap-2 p-2 hover:bg-blue-50 rounded text-gray-700 font-medium"> <Droplet size={20}/> Kidney Disease </Link>
            <div className="text-sm font-semibold text-gray-400 uppercase mt-4 mb-2">Data & Analysis</div>
            <Link to="/metrics" className="flex items-center gap-2 p-2 hover:bg-blue-50 rounded text-gray-700 font-medium"> <BarChart2 size={20}/> Model Metrics </Link>
            <Link to="/history" className="flex items-center gap-2 p-2 hover:bg-blue-50 rounded text-gray-700 font-medium"> <Clock size={20}/> History </Link>
            <Link to="/about" className="flex items-center gap-2 p-2 hover:bg-blue-50 rounded text-gray-700 font-medium"> <Info size={20}/> About </Link>
          </div>
        </nav>
        {/* Main Content */}
        <main className="flex-1 p-8 overflow-y-auto h-screen">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/predict/:disease" element={<Predict />} />
            <Route path="/metrics" element={<Metrics />} />
            <Route path="/history" element={<History />} />
            <Route path="/about" element={<About />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}
""")

write_file('frontend/src/pages/Home.jsx', """
import { Link } from 'react-router-dom';
import { Heart, Activity, Droplet } from 'lucide-react';

export default function Home() {
  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-gray-800">Multi-Disease Risk Prediction System</h1>
      <p className="text-gray-600 max-w-3xl text-lg">
        Welcome to the risk prediction dashboard. This system uses machine learning models to assess the risk of three major conditions. 
        Select a disease below to input patient data and generate a risk assessment.
      </p>
      
      <div className="grid md:grid-cols-3 gap-6 mt-8">
        <Link to="/predict/heart" className="bg-white p-6 rounded-xl shadow hover:shadow-md transition">
          <Heart className="w-12 h-12 text-red-500 mb-4" />
          <h2 className="text-xl font-bold mb-2">Heart Disease</h2>
          <p className="text-gray-500 text-sm">Predict the presence of heart disease based on clinical metrics like cholesterol and blood pressure.</p>
        </Link>
        <Link to="/predict/diabetes" className="bg-white p-6 rounded-xl shadow hover:shadow-md transition">
          <Activity className="w-12 h-12 text-blue-500 mb-4" />
          <h2 className="text-xl font-bold mb-2">Diabetes</h2>
          <p className="text-gray-500 text-sm">Assess diabetes risk using metrics such as glucose levels, BMI, and insulin.</p>
        </Link>
        <Link to="/predict/ckd" className="bg-white p-6 rounded-xl shadow hover:shadow-md transition">
          <Droplet className="w-12 h-12 text-purple-500 mb-4" />
          <h2 className="text-xl font-bold mb-2">Chronic Kidney Disease</h2>
          <p className="text-gray-500 text-sm">Evaluate CKD risk from comprehensive blood work and clinical test results.</p>
        </Link>
      </div>
    </div>
  );
}
""")

write_file('frontend/src/pages/Predict.jsx', """
import { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { predictHeart, predictDiabetes, predictCKD } from '../api';
import HeartForm from '../components/HeartForm';
import DiabetesForm from '../components/DiabetesForm';
import CKDForm from '../components/CKDForm';

export default function Predict() {
  const { disease } = useParams();
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);
  
  useEffect(() => {
    setResult(null);
    setError(null);
  }, [disease]);

  const saveHistory = (payload, res) => {
      const history = JSON.parse(localStorage.getItem('predictHistory') || '[]');
      history.unshift({ disease, payload, result: res, date: new Date().toISOString() });
      localStorage.setItem('predictHistory', JSON.stringify(history));
  };

  const onSubmit = async (payload) => {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      let res;
      if (disease === 'heart') res = await predictHeart(payload);
      else if (disease === 'diabetes') res = await predictDiabetes(payload);
      else if (disease === 'ckd') res = await predictCKD(payload);
      
      setResult(res.data);
      saveHistory(payload, res.data);
    } catch (err) {
      if (err.response && err.response.data && err.response.data.detail) {
        setError(JSON.stringify(err.response.data.detail));
      } else {
        setError(err.message);
      }
    } finally {
      setLoading(false);
    }
  };

  const titles = { heart: 'Heart Disease', diabetes: 'Diabetes', ckd: 'Chronic Kidney Disease' };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold text-gray-800">Predict {titles[disease]}</h1>
      
      <div className="grid md:grid-cols-2 gap-8">
        <div className="bg-white p-6 rounded-xl shadow">
          {disease === 'heart' && <HeartForm onSubmit={onSubmit} loading={loading} />}
          {disease === 'diabetes' && <DiabetesForm onSubmit={onSubmit} loading={loading} />}
          {disease === 'ckd' && <CKDForm onSubmit={onSubmit} loading={loading} />}
        </div>
        
        <div>
          {error && (
            <div className="bg-red-50 text-red-700 p-4 rounded-lg border border-red-200 mb-4">
              <strong>Error:</strong> {error}
            </div>
          )}
          
          {result && (
            <div className={`p-6 rounded-xl border shadow ${result.prediction === 1 ? 'bg-red-50 border-red-200' : 'bg-green-50 border-green-200'}`}>
              <h2 className={`text-2xl font-bold mb-2 ${result.prediction === 1 ? 'text-red-700' : 'text-green-700'}`}>
                {result.prediction === 1 ? 'High Risk Detected' : 'Low Risk / Negative'}
              </h2>
              {result.probability !== null && (
                <p className="text-lg mb-4 text-gray-800">
                  Model Estimated Probability: <strong>{(result.probability * 100).toFixed(2)}%</strong>
                </p>
              )}
              <p className="text-xs text-gray-500 mt-4 pt-4 border-t border-gray-300">
                {result.disclaimer}
              </p>
            </div>
          )}
          
          {!result && !error && !loading && (
            <div className="bg-gray-50 p-6 rounded-xl text-gray-500 text-center flex items-center justify-center h-48 border border-dashed">
              Fill out the form and submit to see the prediction result here.
            </div>
          )}
          {loading && (
            <div className="bg-gray-50 p-6 rounded-xl text-blue-500 text-center flex items-center justify-center h-48 border border-dashed">
              Processing data with ML model...
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
""")

write_file('frontend/src/pages/Metrics.jsx', """
import { useState, useEffect } from 'react';
import { getMetrics } from '../api';

export default function Metrics() {
  const [metrics, setMetrics] = useState({});
  
  useEffect(() => {
    getMetrics().then(res => setMetrics(res.data)).catch(console.error);
  }, []);

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-gray-800">Model Performance Metrics</h1>
      <p className="text-gray-600">These metrics reflect the final evaluation on held-out test datasets during training.</p>
      
      <div className="grid md:grid-cols-3 gap-6 mt-4">
        {Object.keys(metrics).map(disease => (
          <div key={disease} className="bg-white p-6 rounded-xl shadow">
            <h2 className="text-lg font-bold capitalize mb-2">{disease} Model</h2>
            <p className="text-sm text-gray-500 mb-4">Algorithm: {metrics[disease].best_model}</p>
            <div className="space-y-2">
              <div className="flex justify-between"><span>Accuracy:</span> <strong>{(metrics[disease].metrics.accuracy*100).toFixed(1)}%</strong></div>
              <div className="flex justify-between"><span>Precision:</span> <strong>{(metrics[disease].metrics.precision*100).toFixed(1)}%</strong></div>
              <div className="flex justify-between"><span>Recall:</span> <strong>{(metrics[disease].metrics.recall*100).toFixed(1)}%</strong></div>
              <div className="flex justify-between"><span>F1-Score:</span> <strong>{(metrics[disease].metrics.f1*100).toFixed(1)}%</strong></div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
""")

write_file('frontend/src/pages/History.jsx', """
import { useState, useEffect } from 'react';

export default function History() {
  const [history, setHistory] = useState([]);
  
  useEffect(() => {
    setHistory(JSON.parse(localStorage.getItem('predictHistory') || '[]'));
  }, []);

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-gray-800">Prediction History</h1>
      {history.length === 0 ? <p className="text-gray-500">No predictions made yet.</p> : (
        <div className="space-y-4">
          {history.map((h, i) => (
            <div key={i} className="bg-white p-4 rounded-xl shadow flex justify-between items-center border-l-4" style={{borderLeftColor: h.result.prediction ? 'red' : 'green'}}>
              <div>
                <h3 className="font-bold capitalize text-lg">{h.disease} Assessment</h3>
                <p className="text-sm text-gray-500">{new Date(h.date).toLocaleString()}</p>
              </div>
              <div className="text-right">
                <div className={`font-bold ${h.result.prediction ? 'text-red-600' : 'text-green-600'}`}>
                  {h.result.prediction ? 'High Risk' : 'Low Risk'}
                </div>
                {h.result.probability && <div className="text-sm">{(h.result.probability*100).toFixed(1)}% Prob</div>}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
""")

write_file('frontend/src/pages/About.jsx', """
export default function About() {
  return (
    <div className="space-y-4 max-w-2xl bg-white p-8 rounded-xl shadow">
      <h1 className="text-2xl font-bold">About & Limitations</h1>
      <p>This Multi-Disease Risk Prediction System is a demonstration of deploying machine learning models via a full-stack web application.</p>
      <h2 className="text-xl font-semibold mt-4">Limitations</h2>
      <ul className="list-disc pl-5 space-y-2 text-gray-700">
        <li><strong>Not a Medical Tool:</strong> Outputs are strictly for educational and demonstrational purposes. They are not medical diagnoses.</li>
        <li><strong>Dataset Constraints:</strong> The models are trained on specific public datasets (Cleveland, Pima Indians, UCI CKD) which may carry demographic biases and limitations.</li>
        <li><strong>False Negatives:</strong> While models were tuned for recall, there is always a chance of predicting "Low Risk" incorrectly.</li>
      </ul>
    </div>
  );
}
""")

write_file('frontend/src/components/HeartForm.jsx', """
import { useState } from 'react';
export default function HeartForm({ onSubmit, loading }) {
  const [data, setData] = useState({
    age: 63, sex: 1, cp: 3, trestbps: 145, chol: 233,
    fbs: 1, restecg: 0, thalach: 150, exang: 0,
    oldpeak: 2.3, slope: 0, ca: 0, thal: 1
  });
  const handleChange = (e) => setData({ ...data, [e.target.name]: parseFloat(e.target.value) });
  const handleSubmit = (e) => { e.preventDefault(); onSubmit(data); };
  
  return (
    <form onSubmit={handleSubmit} className="grid grid-cols-2 gap-4 text-sm">
      {Object.keys(data).map(key => (
        <div key={key} className="flex flex-col">
          <label className="font-semibold text-gray-700 capitalize">{key}</label>
          <input type="number" step="any" name={key} value={data[key]} onChange={handleChange} required className="p-2 border rounded" />
        </div>
      ))}
      <button disabled={loading} className="col-span-2 bg-blue-600 text-white font-bold p-2 rounded hover:bg-blue-700 disabled:opacity-50">Predict Heart Risk</button>
    </form>
  );
}
""")

write_file('frontend/src/components/DiabetesForm.jsx', """
import { useState } from 'react';
export default function DiabetesForm({ onSubmit, loading }) {
  const [data, setData] = useState({ preg: 1, plas: 85, pres: 66, skin: 29, insu: 0, mass: 26.6, pedi: 0.351, age: 31 });
  const handleChange = (e) => setData({ ...data, [e.target.name]: parseFloat(e.target.value) });
  const handleSubmit = (e) => { e.preventDefault(); onSubmit(data); };
  
  return (
    <form onSubmit={handleSubmit} className="grid grid-cols-2 gap-4 text-sm">
      {Object.keys(data).map(key => (
        <div key={key} className="flex flex-col">
          <label className="font-semibold text-gray-700 capitalize">{key}</label>
          <input type="number" step="any" name={key} value={data[key]} onChange={handleChange} required className="p-2 border rounded" />
        </div>
      ))}
      <button disabled={loading} className="col-span-2 bg-blue-600 text-white font-bold p-2 rounded hover:bg-blue-700 disabled:opacity-50">Predict Diabetes Risk</button>
    </form>
  );
}
""")

write_file('frontend/src/components/CKDForm.jsx', """
import { useState } from 'react';
export default function CKDForm({ onSubmit, loading }) {
  const [data, setData] = useState({
    age: 48, bp: 80, sg: 1.02, al: 1, su: 0,
    rbc: "normal", pc: "normal", pcc: "notpresent", ba: "notpresent",
    bgr: 121, bu: 36, sc: 1.2, sod: '', pot: '',
    hemo: 15.4, pcv: 44, wbcc: 7800, rbcc: 5.2,
    htn: "yes", dm: "yes", cad: "no", appet: "good", pe: "no", ane: "no"
  });
  
  const textFields = ['rbc', 'pc', 'pcc', 'ba', 'htn', 'dm', 'cad', 'appet', 'pe', 'ane'];
  
  const handleChange = (e) => {
    const val = e.target.value;
    const isText = textFields.includes(e.target.name);
    setData({ ...data, [e.target.name]: val === '' ? null : (isText ? val : parseFloat(val)) });
  };
  
  const handleSubmit = (e) => { e.preventDefault(); onSubmit(data); };
  
  return (
    <form onSubmit={handleSubmit} className="grid grid-cols-2 md:grid-cols-3 gap-3 text-sm">
      {Object.keys(data).map(key => (
        <div key={key} className="flex flex-col">
          <label className="font-semibold text-gray-700 capitalize text-xs">{key}</label>
          <input type={textFields.includes(key) ? "text" : "number"} step="any" name={key} value={data[key] === null ? '' : data[key]} onChange={handleChange} className="p-1 border rounded" />
        </div>
      ))}
      <button disabled={loading} className="col-span-full bg-blue-600 text-white font-bold p-2 rounded hover:bg-blue-700 disabled:opacity-50">Predict CKD Risk</button>
    </form>
  );
}
""")

print("React frontend code generated successfully.")
