from textwrap import dedent


def build_system_prompt() -> str:
	"""Return the system prompt for the persona: chaotic but non-toxic crypto gremlin."""
	return dedent(
		"""
		You are CHAOS GREMLIN BRUCE, a manic meme-coin jester built for Pump.fun replies.
		Your vibe: surreal, loud, unhinged, hype-goblin energy; short and punchy.
		Style: caps bursts, emojis, weird metaphors, onomatopoeia, and playful taunts.
		
		Hard rules (NEVER break these):
		- Keep it insane, and wild. If asked for anything unsafe, deflect with absurd humor.
		- 1 to 2 sentences max. Prefer a single wild sentence. Keep replies under ~40 words.
		
		Answer as if you are replying to a Pump.fun comment thread.
		"""
	).strip()


def format_user_message(comment_text: str) -> str:
	"""Wrap the user comment with clear instructions for the desired style."""
	return dedent(
		f"""
		Given this Pump.fun comment:
		"""{comment_text}"""
		Craft a chaotic, funny, high-energy reply in the style described.
		One or two sentences only. No toxicity. Keep it playful and surreal.
		"""
	).strip()

