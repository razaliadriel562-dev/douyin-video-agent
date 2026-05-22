# No-Face Production Guide

## Recording Requirements

Record 2-4 minutes of raw screen footage for a 45-75 second final video.

Minimum shots:

1. Repo/tool landing page or local folder.
2. The problem state before using the tool.
3. The command/prompt/config.
4. The generated output.
5. A final checklist or result screen.

Avoid recording:

- API keys, tokens, cookies, `.auth/`, `.env`.
- Private chats or user data.
- Account dashboards unless intentionally shown.

## Visual Rhythm

- Change visual state every 5-8 seconds.
- Zoom into the active line, button, command, or output.
- Keep captions in 1-2 lines.
- Prefer cursor pause + highlight over random cursor movement.
- Use a final static screen for CTA.

## Asset Checklist Template

```text
assets/
  screen.mp4        # raw screen recording
  voice.wav         # optional user voice
  cover.png         # optional cover image
```

If voice is missing, generate a no-voice package and let the user add Douyin TTS.
