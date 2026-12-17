import {StrictMode} from 'react';
import {createRoot} from 'react-dom/client';
import './globals.css';
import {Shell} from './shell/Shell';
import Page from './pages/Sfn';

createRoot(document.getElementById('root')!).render(
  <StrictMode><Shell><Page /></Shell></StrictMode>,
);
