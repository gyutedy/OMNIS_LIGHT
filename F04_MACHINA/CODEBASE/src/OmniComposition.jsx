import React from 'react';
import {
  AbsoluteFill, OffthreadVideo, Sequence, useCurrentFrame, useVideoConfig, staticFile,
} from 'remotion';

// F04_MACHINA — même contrat que F03_FULGUR (omnis.text.v1).
// L'audio n'est PAS géré ici : il est muxé par machina_render.py après le rendu.

const POSITIONS = {
  center: { justifyContent: 'center', alignItems: 'center' },
  top: { justifyContent: 'flex-start', alignItems: 'center' },
  center_bottom: { justifyContent: 'flex-end', alignItems: 'center' },
  center_left: { justifyContent: 'center', alignItems: 'flex-start' },
};

function TextOverlay({ overlay, frame, fps }) {
  const {
    content, animation = 'word_by_word', size = 96, color = '#FFFFFF',
    stroke_color = '#000000', stroke_width = 3, position = 'center',
    glow_intensity = 0, depth_3d = 0, duration_s = 2.6,
  } = overlay;
  const words = String(content || '').split(' ');
  const reveal = Math.max(duration_s * fps * 0.6, words.length * 8);
  const perWord = reveal / words.length;

  const shadow = glow_intensity > 0
    ? Array.from({ length: Math.max(1, Math.round(glow_intensity / 25)) },
        (_, i) => `0 0 ${[3, 6, 12, 20][i]}px ${color}`).join(', ')
    : '2px 4px 8px rgba(0,0,0,0.9)';

  const base = {
    fontFamily: 'Anton, Impact, Arial Black, sans-serif',
    fontSize: size, color, fontWeight: 900, textTransform: 'uppercase',
    WebkitTextStroke: `${stroke_width}px ${stroke_color}`,
    textShadow: shadow, lineHeight: 1.1, textAlign: 'center',
    maxWidth: '85%', pointerEvents: 'none',
  };

  if (animation === 'word_by_word') {
    return (
      <div style={{ ...POSITIONS[position] || POSITIONS.center, ...base, display: 'flex', flexWrap: 'wrap', justifyContent: 'center' }}>
        {words.map((w, i) => {
          const local = frame - i * perWord;
          const opacity = Math.max(0, Math.min(1, local / 8));
          const scale = 0.8 + 0.2 * opacity;
          return <span key={i} style={{ opacity, display: 'inline-block', transform: `scale(${scale})`, margin: '0 0.12em' }}>{w}</span>;
        })}
      </div>
    );
  }

  const opacity = animation === 'pop' ? Math.min(1, frame / 6)
    : animation === 'fade_in' ? Math.min(1, frame / 15)
    : animation === 'fade_in_slow' ? Math.min(1, frame / 30) : 1;
  const scale = animation === 'pop' ? 0.8 + 0.2 * Math.min(1, frame / 6) : 1;

  return (
    <AbsoluteFill style={{ ...POSITIONS[position] || POSITIONS.center, opacity, transform: `scale(${scale})` }}>
      <div style={{ ...base, textShadow: depth_3d > 0 ? `${depth_3d}px ${depth_3d}px 0 #000, ${shadow}` : shadow }}>{content}</div>
    </AbsoluteFill>
  );
}

export const OmniComposition = ({ codex }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();
  const data = codex || {};

  return (
    <AbsoluteFill style={{ backgroundColor: '#000' }}>
      <AbsoluteFill style={{ filter: data.color_css_filter || undefined }}>
        <OffthreadVideo src={staticFile('video_assemblee.mp4')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
      </AbsoluteFill>

      {data.vignette > 0 && (
        <AbsoluteFill style={{ background: `radial-gradient(ellipse at center, transparent 40%, rgba(0,0,0,${data.vignette}) 100%)`, pointerEvents: 'none' }} />
      )}

      {(data.text_overlays || []).map((overlay, i) => {
        const start = Math.round((overlay.offset_in_segment || 0) * fps);
        const dur = Math.round((overlay.duration_s || 2.6) * fps);
        return (
          <Sequence key={overlay.id || i} from={start} durationInFrames={dur}>
            <TextOverlay overlay={overlay} frame={frame - start} fps={fps} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
