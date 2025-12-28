# Screen Advisor Kernel (LM Studio)

Screen Advisor Kernel is a small Python kernel and module setup for experimenting
with local vision models through LM Studio. It captures your screen, sends the
image to a vision-capable model, and shows concise, practical guidance in a
Windows-friendly UI.

## Features
- Local-first workflow against LM Studio's OpenAI-compatible server
- Rolling memory window to keep context within limits
- Simple Tkinter UI with manual and auto modes
- Full virtual screen capture for multi-monitor setups

## Requirements
- Python 3.9+
- LM Studio running with the OpenAI-compatible server enabled
- A vision-capable model (for example, `zai-org/glm-4.6v-flash`)

## Quick start
```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python main.py --model zai-org/glm-4.6v-flash
```

## Configuration
### Environment variables
- `LMSTUDIO_BASE_URL` (default: `http://localhost:1234/v1`)
- `LMSTUDIO_MODEL` (default: `zai-org/glm-4.6v-flash`)

### Common options
```bash
python main.py \
  --base-url http://localhost:1234/v1 \
  --model zai-org/glm-4.6v-flash \
  --interval 5 \
  --no-auto
```

Key flags:
- `--interval`: seconds between automatic screen checks
- `--no-auto`: start with auto screen analysis disabled
- `--system-prompt`: system prompt that defines the advisor behavior
- `--screen-prompt`: prompt sent with each screenshot
- `--temperature`: sampling temperature for the model
- `--max-tokens`: max tokens for the response
- `--max-history-chars`: approximate max chars kept in memory
- `--max-history-messages`: max messages kept in memory

## Usage tips
- Use Start/Stop to control automatic analysis.
- Adjust the interval field to control how often screenshots are sent.
- If responses are too verbose, reduce `--max-tokens`.
- Use `--system-prompt` to change the assistant tone or language.

## Privacy and safety
- The app captures the full virtual screen at the configured interval.
- Avoid running it while sensitive information is visible.
- Use `--no-auto` to start in manual mode.

## Project layout
```text
kernel/           Core client, memory, and screen capture
modules/advisor/  UI and prompts for the advisor module
main.py           CLI entry point
```

## Status
Functional prototype for local vision model workflows.

## Contributing
See `CONTRIBUTING.md` for development and pull request guidance.

## License
MIT. See `LICENSE`.
