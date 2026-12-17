// Review preview: both pages in one HTML file, switched by the URL hash (#home, #sfn-data-centre).
import {StrictMode, useEffect, useState} from 'react';
import {createRoot} from 'react-dom/client';
import './globals.css';
import {Shell} from './shell/Shell';
import Home from './pages/Home';
import Sfn from './pages/Sfn';

function App() {
  const [hash, setHash] = useState(location.hash);
  useEffect(() => {
    const on = () => { setHash(location.hash); if (location.hash === '#home' || location.hash === '#sfn-data-centre' || !location.hash) window.scrollTo(0, 0); };
    addEventListener('hashchange', on); return () => removeEventListener('hashchange', on);
  }, []);
  return <Shell>{hash === '#sfn-data-centre' ? <Sfn key="sfn" /> : <Home key="home" />}</Shell>;
}
createRoot(document.getElementById('root')!).render(<StrictMode><App /></StrictMode>);
