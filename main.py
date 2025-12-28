import argparse
import os

from modules.advisor.app import run as run_advisor
from modules.advisor.prompts import SCREEN_PROMPT, SYSTEM_PROMPT


def build_parser():
    parser = argparse.ArgumentParser(description="Screen advisor kernel launcher")
    parser.add_argument(
        "--module",
        choices=["advisor"],
        default="advisor",
        help="Which module to run",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("LMSTUDIO_BASE_URL", "http://localhost:1234/v1"),
        help="LM Studio base URL (default: http://localhost:1234/v1)",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("LMSTUDIO_MODEL", "zai-org/glm-4.6v-flash"),
        help="Model name loaded in LM Studio",
    )
    parser.add_argument(
        "--system-prompt",
        default=SYSTEM_PROMPT,
        help="System prompt for the advisor",
    )
    parser.add_argument(
        "--screen-prompt",
        default=SCREEN_PROMPT,
        help="Prompt sent with each screenshot",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=5.0,
        help="Seconds between automatic screen checks",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.2,
        help="Sampling temperature",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=None,
        help="Max tokens for the response",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=120,
        help="Request timeout in seconds",
    )
    parser.add_argument(
        "--max-history-chars",
        type=int,
        default=12000,
        help="Approximate max chars kept in memory",
    )
    parser.add_argument(
        "--max-history-messages",
        type=int,
        default=40,
        help="Max messages kept in memory",
    )
    parser.add_argument(
        "--no-auto",
        action="store_true",
        help="Start with auto screen analysis disabled",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.auto_start = not args.no_auto

    if args.module == "advisor":
        run_advisor(args)
    else:
        raise SystemExit(f"Unknown module: {args.module}")


if __name__ == "__main__":
    main()
