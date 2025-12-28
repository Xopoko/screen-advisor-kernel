# Contributing

Thanks for your interest in improving Screen Advisor Kernel.

## Development setup
```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Running locally
```bash
python main.py --model zai-org/glm-4.6v-flash
```

## Code style
- Keep changes focused and easy to review.
- Follow PEP 8 style conventions.
- Prefer clear naming over cleverness.
- Avoid adding new dependencies without discussion.

## Pull requests
- Create a topic branch from `main`.
- Describe the problem and the proposed solution.
- Include a short test plan (manual steps are fine).
- Update documentation if behavior changes.
