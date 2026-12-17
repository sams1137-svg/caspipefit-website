// 3D product model island. The three.js viewer (site/viewer3d -> assets/cas3d.js) mounts itself on
// an element with class "cas3d" and data-model, into its ".cas3d__stage" child. Astryx has no 3D
// viewer, so this is a custom island; its frame, tabs and drawing fallback are Astryx components.
import {useEffect, useState} from 'react';
import * as stylex from '@stylexjs/stylex';
import {colorVars, radiusVars} from '@astryxdesign/core/theme/tokens.stylex';
import {TabList, Tab} from '@astryxdesign/core/TabList';
import {VStack} from '@astryxdesign/core/Layout';
import {Text} from '@astryxdesign/core/Text';
import {ASSET, ROOT} from '../data/paths';

const styles = stylex.create({
  stage: {position: 'relative', width: '100%', minHeight: 320, cursor: 'grab', backgroundColor: colorVars['--color-background-muted'], borderRadius: radiusVars['--radius-container'], overflow: 'hidden'},
  hidden: {display: 'none'},
  drawing: {width: '100%'},
});

let loaded = false;
function loadViewer() {
  if (loaded) return; loaded = true;
  const s = document.createElement('script'); s.src = `${ASSET}cas3d.js`; s.defer = true; document.body.appendChild(s);
}

export function Viewer3D({model, drawingSvg, drawingLabel}: {model: string; drawingSvg: string; drawingLabel: string}) {
  const [view, setView] = useState('3d');
  useEffect(loadViewer, []);
  return (
    <VStack gap={3}>
      <TabList value={view} onChange={setView} hasDivider>
        <Tab value="3d" label="3D model" />
        <Tab value="2d" label="Drawing" />
      </TabList>
      <div data-model={model} className={`cas3d ${stylex.props(view !== '3d' && styles.hidden).className ?? ''}`}>
        <div className={`cas3d__stage ${stylex.props(styles.stage).className ?? ''}`} />
        <Text type="supporting" color="secondary">Drag to rotate</Text>
      </div>
      <VStack gap={2} xstyle={view !== '2d' ? styles.hidden : undefined}>
        <div role="img" aria-label={drawingLabel} {...stylex.props(styles.drawing)} dangerouslySetInnerHTML={{__html: drawingSvg}} />
        <Text type="supporting" color="secondary">{drawingLabel}</Text>
      </VStack>
    </VStack>
  );
}
