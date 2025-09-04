import argparse
import sys

from .llm_client import generate_reply
from .tts import speak
from .motion import MotionController


def main() -> int:
	parser = argparse.ArgumentParser(description="Chaotic Pump.fun reply bot (local LLM + TTS)")
	parser.add_argument("comment", nargs="?", help="Single Pump.fun comment text. If omitted, reads stdin.")
	parser.add_argument("--no-speak", dest="no_speak", action="store_true", help="Do not speak the reply, just print")
	args = parser.parse_args()

	if args.comment:
		comment_text = args.comment
	else:
		comment_text = sys.stdin.read().strip()
		if not comment_text:
			print("No input provided.")
			return 1

	reply = generate_reply(comment_text)
	print(reply)

	# Move while speaking (best-effort)
	mover = MotionController()
	try:
		if not args.no_speak:
			mover.start()
			speak(reply)
	finally:
		mover.stop()
	return 0


if __name__ == "__main__":
	sys.exit(main())


