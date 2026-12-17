import {StrictMode} from 'react';
import {createRoot} from 'react-dom/client';
import './globals.css';
import {Shell} from './shell/Shell';
import Page from './pages/Home';

createRoot(document.getElementById('root')!).render(
  <StrictMode><Shell><Page /></Shell></StrictMode>,
);
