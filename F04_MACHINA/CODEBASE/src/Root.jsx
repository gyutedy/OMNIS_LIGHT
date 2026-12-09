import React from 'react';
import { Composition } from 'remotion';
import { OmniComposition } from './OmniComposition';

// F04_MACHINA — composition enregistrée pour le rendu Remotion.
// Le fichier codex.json est copié dans public/ avant le rendu par machina_render.py.
import codex from '../public/codex.json';

export const RemotionRoot = () => {
  const fps = (codex && codex.video && codex.video.fps) || 30;
  const width = (codex && codex.video && codex.video.width) || 1080;
  const height = (codex && codex.video && codex.video.height) || 1920;
  const frames = Math.round((codex && codex.video && codex.video.total_s) * fps) || 900;

  return (
    <Composition
      id="OmniShort"
      component={OmniComposition}
      durationInFrames={frames}
      fps={fps}
      width={width}
      height={height}
      defaultProps={{ codex }}
    />
  );
};
