// Hero animation island: the CAS assembly video is a "stacked alpha" H.264 MP4 (colour in the top half,
// alpha in the bottom half) drawn on a WebGL canvas, so it plays with transparency on every browser,
// iPhone and Safari included. Ported from site/herovid.js. Not an Astryx component: Astryx has no
// alpha-video player, so this stays a custom island inside an Astryx AspectRatio.
import {useEffect, useRef, useState} from 'react';
import * as stylex from '@stylexjs/stylex';
import {AspectRatio} from '@astryxdesign/core/AspectRatio';
import {IconButton} from '@astryxdesign/core/IconButton';
import {Icon} from '@astryxdesign/core/Icon';
import {SpeakerWaveIcon, SpeakerXMarkIcon} from '@heroicons/react/24/outline';
import {VStack} from '@astryxdesign/core/Layout';
import {ASSET, ROOT} from '../data/paths';

const styles = stylex.create({
  fill: {display: 'block', width: '100%', height: '100%'},
  hidden: {visibility: 'hidden'},
  poster: {position: 'absolute', insetInlineStart: 0, insetBlockStart: 0, width: '100%', height: '100%', objectFit: 'contain'},
  video: {position: 'absolute', insetInlineStart: 0, insetBlockStart: 0, width: 2, height: 2, opacity: 0.01, pointerEvents: 'none'},
});

export function HeroVideo() {
  const cv = useRef<HTMLCanvasElement>(null);
  const vid = useRef<HTMLVideoElement>(null);
  const [showPoster, setShowPoster] = useState(true);
  const [muted, setMuted] = useState(true);

  useEffect(() => {
    const canvas = cv.current!, v = vid.current!;
    const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
    let gl: WebGLRenderingContext | null = null;
    try { gl = canvas.getContext('webgl', {premultipliedAlpha: true, alpha: true}); } catch { gl = null; }
    if (!gl || reduce) return;
    const sh = (t: number, src: string) => { const s = gl!.createShader(t)!; gl!.shaderSource(s, src); gl!.compileShader(s); return s; };
    const pr = gl.createProgram()!;
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, 'attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}'));
    gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, 'precision mediump float;uniform sampler2D t;varying vec2 u;void main(){vec3 c=texture2D(t,vec2(u.x,u.y*.5)).rgb;float a=texture2D(t,vec2(u.x,u.y*.5+.5)).r;a=clamp((a-.02)*1.04,0.,1.);gl_FragColor=vec4(c*a,a);}'));
    gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
    gl.useProgram(pr);
    const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const l = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
    const tx = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, tx);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(k => gl!.texParameteri(gl!.TEXTURE_2D, k, gl!.CLAMP_TO_EDGE));
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    let drawn = false, raf = 0, bad = false;
    const draw = () => {
      if (bad || v.readyState < 2) return;
      try { gl!.texImage2D(gl!.TEXTURE_2D, 0, gl!.RGBA, gl!.RGBA, gl!.UNSIGNED_BYTE, v); } catch { bad = true; setShowPoster(true); return; }
      gl!.viewport(0, 0, canvas.width, canvas.height); gl!.clearColor(0, 0, 0, 0); gl!.clear(gl!.COLOR_BUFFER_BIT); gl!.drawArrays(gl!.TRIANGLE_STRIP, 0, 4);
      if (!drawn) { drawn = true; setShowPoster(false); }
    };
    const loop = () => { draw(); raf = !v.paused && !v.ended ? requestAnimationFrame(loop) : 0; };
    const kick = () => { if (!raf) raf = requestAnimationFrame(loop); };
    v.addEventListener('playing', kick); v.addEventListener('seeked', draw); v.addEventListener('ended', draw);
    v.addEventListener('error', () => { bad = true; setShowPoster(true); });
    v.addEventListener('volumechange', () => setMuted(v.muted));
    v.muted = true; v.play()?.catch(() => {});
    const t = setTimeout(() => { if (!drawn) setShowPoster(true); }, 8000);
    return () => { clearTimeout(t); cancelAnimationFrame(raf); };
  }, []);

  const toggleSound = () => {
    const v = vid.current!;
    if (v.muted || v.paused || v.ended) {
      v.muted = false; try { v.currentTime = 0; } catch { /* ignore */ }
      v.play()?.catch(() => { v.muted = true; v.play()?.catch(() => {}); });
    } else v.muted = true;
    setMuted(v.muted);
  };

  return (
    <VStack gap={2} hAlign="center" width="100%">
      <AspectRatio ratio={16 / 9} role="img" aria-label="CAS logo assembling from pipes, flanges and a valve">
        <canvas ref={cv} width={960} height={540} {...stylex.props(styles.fill, showPoster && styles.hidden)} />
        {showPoster && <img src={`${ASSET}cas-logo-anim-poster.webp`} alt="" width={1280} height={720} {...stylex.props(styles.poster)} />}
        <video ref={vid} src={`${ASSET}cas-logo-anim.mp4`} muted playsInline preload="auto" {...stylex.props(styles.video)} />
      </AspectRatio>
      <IconButton
        label={muted ? 'Play with sound' : 'Mute sound'}
        tooltip={muted ? 'Play with sound' : 'Mute sound'}
        variant="secondary"
        icon={<Icon icon={muted ? SpeakerXMarkIcon : SpeakerWaveIcon} size="sm" color="inherit" />}
        onClick={toggleSound}
      />
    </VStack>
  );
}
