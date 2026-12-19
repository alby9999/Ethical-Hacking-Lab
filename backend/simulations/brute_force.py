"""Educational Brute-Force Attack Simulator (Simplified & Bounded).

SAFETY NOTICE:
- Strictly educational, local, and bounded inside this training platform.
- Can safely find ONLY:
    1. Short fictional numeric PINs (1–4 digits, e.g., '0429', '1234', '4821')
    2. Short fictional lowercase words (1–3 letters, e.g., 'hi', 'cat', 'xyz')
    3. Common weak words & simple pattern rules from a small predefined list
       (e.g., 'password', 'summer2026', 'Hello123', 'Cat!')
- For stronger passwords, NO unrestricted cracking is attempted — instead, a
  clear bounded mathematical estimate explains why attackers give up.
- Never stores, logs, or transmits the user's sample password externally.
"""

import math
import string

# Curated educational dictionary of common everyday simple words (strictly local bounded demo)
SAMPLE_WEAK_WORDLIST = [
    # Classic weak passwords
    "password", "qwerty", "abc123", "admin", "welcome", "letmein", "iloveyou",
    "monkey", "dragon", "master", "shadow", "sunshine", "football", "princess",
    "login", "secret", "pass", "pass123", "user", "guest", "test", "demo",
    "1234", "0000", "1111", "12345", "123456", "1234567", "12345678", "654321",
    "qwerty123", "p@ssword", "trustno1", "starwars", "cyber123", "summer2026",
    "winter2026", "hello123", "test1234", "welcome1", "admin123", "access",
    "freedom", "awesome", "forever", "nothing", "whatever", "change", "default",
    "qwertyuiop", "asdfgh", "zxcvbn", "hunter", "killer", "ranger", "walker",
    # Everyday greetings & adjectives
    "hello", "world", "happy", "lucky", "smile", "peace", "dream", "magic",
    "super", "power", "brave", "smart", "sweet", "fresh", "sunny", "rainy",
    "bright", "quiet", "clean", "clear", "quick", "proud", "kind", "royal",
    "noble", "solid", "prime", "grand", "great", "giant", "magic", "mystic",
    "crazy", "funny", "fancy", "jolly", "merry", "vivid", "calm", "cool",
    "warm", "cold", "soft", "hard", "fast", "slow", "wild", "free", "true",
    "good", "best", "fine", "nice", "rich", "pure", "real", "bold", "safe",
    # Colors & materials
    "blue", "red", "black", "white", "green", "yellow", "orange", "purple",
    "pink", "brown", "grey", "gray", "cyan", "violet", "indigo", "amber",
    "gold", "golden", "silver", "bronze", "copper", "steel", "crystal", "diamond",
    "pearl", "ruby", "jade", "opal", "coral", "ivory", "ebony", "crimson",
    # Seasons, time & nature
    "summer", "winter", "spring", "autumn", "morning", "evening", "night", "today",
    "future", "sunset", "sunrise", "moon", "sun", "star", "stars", "sky",
    "cloud", "clouds", "rain", "storm", "wind", "snow", "frost", "flame",
    "fire", "water", "ocean", "river", "lake", "beach", "island", "forest",
    "jungle", "desert", "valley", "mountain", "hill", "rock", "stone", "sand",
    "earth", "planet", "space", "orbit", "comet", "galaxy", "solar", "lunar",
    "tree", "flower", "rose", "lotus", "tulip", "daisy", "lily", "leaf",
    "grass", "garden", "park", "field", "meadow", "breeze", "thunder", "spark",
    "flash", "light", "dark", "horizon", "rainbow", "breeze", "canyon", "glacier",
    # Animals
    "cat", "dog", "lion", "tiger", "eagle", "hawk", "wolf", "bear",
    "fox", "deer", "horse", "zebra", "panda", "koala", "shark", "whale",
    "dolphin", "turtle", "rabbit", "mouse", "falcon", "raven", "cobra", "viper",
    "snake", "lizard", "monkey", "parrot", "pigeon", "owl", "duck", "goose",
    "sheep", "goat", "cow", "bull", "frog", "crab", "fish", "salmon",
    "beetle", "spider", "butter", "dragonfly", "phoenix", "panther", "jaguar", "cheetah",
    "puppy", "kitten", "bunny", "pony", "camel", "giraffe", "hippo", "rhino",
    # Foods & drinks
    "apple", "banana", "mango", "grape", "lemon", "cherry", "peach", "berry",
    "melon", "coconut", "papaya", "guava", "kiwi", "plum", "pear", "lime",
    "pizza", "burger", "pasta", "bread", "toast", "butter", "cheese", "cookie",
    "cookies", "cake", "candy", "sugar", "honey", "choco", "chocolate", "coffee",
    "tea", "milk", "juice", "soda", "water", "rice", "curry", "noodle",
    "salad", "soup", "steak", "taco", "sushi", "waffle", "donut", "muffin",
    # People, roles & common names
    "family", "friend", "friends", "mother", "father", "sister", "brother", "baby",
    "student", "teacher", "doctor", "nurse", "driver", "player", "winner", "leader",
    "hacker", "coder", "artist", "singer", "dancer", "writer", "farmer", "pilot",
    "knight", "prince", "queen", "king", "wizard", "hero", "legend", "angel",
    "alex", "maya", "john", "mike", "dave", "mark", "paul", "luke",
    "adam", "sam", "ryan", "eric", "kate", "anna", "emma", "lisa",
    "sara", "nina", "tina", "mila", "aria", "omar", "arjun", "rahul",
    "rohan", "amit", "priya", "neha", "ananya", "kiran", "vikram", "alby",
    # Home, school & everyday objects
    "house", "home", "room", "door", "window", "chair", "table", "desk",
    "bed", "lamp", "clock", "watch", "mirror", "bottle", "cup", "glass",
    "plate", "spoon", "knife", "paper", "book", "books", "pencil", "marker",
    "school", "college", "office", "class", "study", "exam", "library", "campus",
    "street", "road", "bridge", "castle", "tower", "palace", "city", "town",
    "village", "market", "store", "shop", "wallet", "money", "coins", "ticket",
    "shirt", "jacket", "shoes", "boots", "hat", "ring", "chain", "bag",
    "car", "bike", "train", "plane", "ship", "boat", "bus", "truck",
    # Tech, cyber & hobbies
    "laptop", "phone", "mobile", "tablet", "screen", "camera", "radio", "music",
    "guitar", "piano", "drums", "violin", "movie", "cinema", "video", "photo",
    "game", "games", "gamer", "ninja", "robot", "rocket", "laser", "radar",
    "cyber", "python", "coding", "linux", "server", "router", "socket", "packet",
    "cipher", "shield", "armor", "portal", "matrix", "vector", "pixel", "chrome",
    "signal", "beacon", "binary", "script", "secure", "safety", "system", "device",
    "energy", "engine", "turbo", "nitro", "alpha", "beta", "gamma", "delta",
    "omega", "sigma", "nexus", "vertex", "prism", "pulse", "frost", "ghost",
    # Sports & places
    "soccer", "cricket", "tennis", "hockey", "chess", "boxing", "golf", "rugby",
    "running", "cycling", "hiking", "skating", "racing", "fitness", "sports", "team",
    "india", "kerala", "delhi", "mumbai", "london", "paris", "tokyo", "dubai",
    "berlin", "sydney", "boston", "canada", "europe", "africa", "asia", "america",
    # Emotions & positive words
    "love", "hope", "faith", "trust", "grace", "honor", "glory", "pride",
    "heart", "soul", "mind", "focus", "vision", "spirit", "joy", "bliss",
    "victory", "triumph", "champion", "genius", "wonder", "fortune", "destiny", "karma",
]

# Remove accidental duplicates while preserving order
SAMPLE_WEAK_WORDLIST = list(dict.fromkeys(SAMPLE_WEAK_WORDLIST))

SIMPLE_RULE_SUFFIXES = ["", "1", "12", "123", "1234", "!", "@", "2024", "2025", "2026", "!2026", "@123"]

ATTACK_METHODS = {
    "auto": {
        "id": "auto",
        "name": "Smart Demo (Auto-Detect)",
        "description": "Tries common words/rules first, then bounded PIN or short-letter guessing.",
        "guesses_per_second_label": "10,000 guesses/sec (simulated)",
        "rate_per_sec": 10_000,
    },
    "dictionary": {
        "id": "dictionary",
        "name": "Smart List (Dictionary + Rules)",
        "description": "Checks common weak words, capitalized versions, and simple endings like 123 or !.",
        "guesses_per_second_label": "10,000 guesses/sec (offline demo)",
        "rate_per_sec": 10_000,
    },
    "exhaustive": {
        "id": "exhaustive",
        "name": "Brute-Force Counter (One by One)",
        "description": "Checks every combination in order (bounded to 1–4 digit PINs or 1–3 lowercase letters; math estimate for longer inputs).",
        "guesses_per_second_label": "10,000,000,000 guesses/sec (fast GPU estimate)",
        "rate_per_sec": 10_000_000_000,
    },
    "hybrid": {
        "id": "hybrid",
        "name": "Hybrid Rule Attack",
        "description": "Combines familiar base words with numbers, years, and symbols.",
        "guesses_per_second_label": "1,000,000 guesses/sec (offline fast hash)",
        "rate_per_sec": 1_000_000,
    },
}

WEAK_SET_LOWER = {w.lower() for w in SAMPLE_WEAK_WORDLIST}


def analyze_password_profile(password: str) -> dict:
    length = len(password)
    has_lower = any(c in string.ascii_lowercase for c in password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_digit = any(c in string.digits for c in password)
    has_symbol = any(c not in string.ascii_letters + string.digits for c in password)

    charset_size = 0
    if has_lower:
        charset_size += 26
    if has_upper:
        charset_size += 26
    if has_digit:
        charset_size += 10
    if has_symbol:
        charset_size += 32
    charset_size = max(charset_size, 1)

    entropy_bits = round(length * math.log2(charset_size), 2) if length > 0 else 0.0
    log10_space = length * math.log10(charset_size) if length > 0 else 0.0

    if log10_space < 15:
        search_space_display = f"{(charset_size ** length):,}"
    else:
        exp = int(math.floor(log10_space))
        mantissa = 10 ** (log10_space - exp)
        search_space_display = f"{mantissa:.2f} × 10^{exp}"

    is_common = password.lower() in WEAK_SET_LOWER
    is_short_pin = password.isdigit() and length <= 4
    is_short_alpha = password.islower() and password.isalpha() and length <= 3

    if is_common or is_short_pin or is_short_alpha or entropy_bits < 30:
        rating = "Very Weak"
        score = min(20, max(5, int(entropy_bits * 0.55)))
    elif entropy_bits < 46:
        rating = "Weak"
        score = 35
    elif entropy_bits < 62:
        rating = "Okay"
        score = 58
    elif entropy_bits < 78:
        rating = "Strong"
        score = 82
    else:
        rating = "Very Strong"
        score = 98

    recommendations = []
    if length < 12:
        recommendations.append("Make it longer (12–16+ characters). Every extra character multiplies guesses dramatically.")
    if not has_upper:
        recommendations.append("Add CAPITAL letters (A–Z) to widen the character pool.")
    if not has_lower:
        recommendations.append("Include lowercase letters (a–z) — or string 3–4 random words together.")
    if not has_digit:
        recommendations.append("Add random digits (avoid years like 2026 or sequences like 123).")
    if not has_symbol:
        recommendations.append("Include symbols like '-', '!', or '#'.")
    if is_common or is_short_pin:
        recommendations.append("Avoid common words, names, and short PINs — attackers test those in the first second.")
    recommendations.append("Turn on Two-Factor Authentication (MFA) for an extra safety lock.")

    return {
        "length": length,
        "charset_size": charset_size,
        "has_lower": has_lower,
        "has_upper": has_upper,
        "has_digit": has_digit,
        "has_symbol": has_symbol,
        "entropy_bits": entropy_bits,
        "log10_search_space": round(log10_space, 2),
        "search_space_display": search_space_display,
        "rating": rating,
        "strength_score": score,
        "recommendations": recommendations,
    }


def _format_duration_from_log10_seconds(log10_sec: float) -> str:
    if log10_sec < -3:
        return "Less than 1 millisecond"
    if log10_sec < 0:
        return f"~{10 ** log10_sec * 1000:.0f} milliseconds"
    if log10_sec < math.log10(60):
        return f"~{10 ** log10_sec:.1f} seconds"
    if log10_sec < math.log10(3600):
        return f"~{(10 ** log10_sec) / 60:.1f} minutes"
    if log10_sec < math.log10(86400):
        return f"~{(10 ** log10_sec) / 3600:.1f} hours"
    if log10_sec < math.log10(86400 * 365):
        return f"~{(10 ** log10_sec) / 86400:.1f} days"
    log10_years = log10_sec - math.log10(86400 * 365.25)
    if log10_years < 3:
        return f"~{10 ** log10_years:.1f} years"
    if log10_years < 6:
        return f"~{10 ** log10_years:,.0f} years"
    if log10_years < 9:
        return f"~{10 ** (log10_years - 6):.1f} million years"
    if log10_years < 12:
        return f"~{10 ** (log10_years - 9):.1f} billion years"
    if log10_years < 15:
        return f"~{10 ** (log10_years - 12):.1f} trillion years"
    return f"~10^{int(log10_years)} years (longer than the age of the universe)"


def _mask_sample_preview(sample: str) -> str:
    if len(sample) <= 2:
        return "*" * len(sample)
    return sample[0] + ("•" * (len(sample) - 2)) + sample[-1]


def _sample_trace(candidates: list[tuple[int, str]], target_idx: int, target_value: str, max_frames: int = 24) -> list[dict]:
    """Produce a smooth, readable ~24-frame visual guessing trace ending on the exact match."""
    frames = []
    if len(candidates) <= max_frames:
        for attempt_num, guess in candidates:
            is_hit = (attempt_num == target_idx)
            frames.append({
                "attempt": attempt_num,
                "candidate": guess,
                "status": "MATCH (Password Found!)" if is_hit else "no_match",
            })
        return frames

    # Sample evenly across the search up to target_idx so animation feels fast & authentic
    step = (len(candidates) - 1) / (max_frames - 1)
    used = set()
    for i in range(max_frames - 1):
        pos = int(round(i * step))
        pos = min(pos, len(candidates) - 2)
        if pos in used:
            continue
        used.add(pos)
        attempt_num, guess = candidates[pos]
        frames.append({
            "attempt": attempt_num,
            "candidate": guess,
            "status": "no_match",
        })
    frames.append({
        "attempt": target_idx,
        "candidate": target_value,
        "status": "MATCH (Password Found!)",
    })
    return frames


def _find_numeric_pin(target: str) -> tuple[bool, int, list[dict]]:
    """Bounded real loop for 1–4 digit fictional numeric PINs (max 10,000 checks)."""
    width = len(target)
    limit = 10 ** width
    target_int = int(target)
    attempt_count = target_int + 1

    # Build a small sampled list without storing all 10k unnecessarily in UI
    sample_indices = set()
    max_frames = 22
    if limit <= max_frames:
        sample_indices = set(range(target_int + 1))
    else:
        for i in range(max_frames - 1):
            idx = int(round(i * (target_int / max(max_frames - 1, 1))))
            sample_indices.add(idx)
        # Include a couple guesses right before target for satisfying drama
        for offset in (3, 2, 1):
            if target_int - offset >= 0:
                sample_indices.add(target_int - offset)
        sample_indices.add(target_int)

    frames = []
    for n in sorted(sample_indices):
        guess = str(n).zfill(width)
        is_hit = (n == target_int)
        frames.append({
            "attempt": n + 1,
            "candidate": guess,
            "status": "MATCH (Password Found!)" if is_hit else "no_match",
        })
    return True, attempt_count, frames


def _find_short_alpha(target: str) -> tuple[bool, int, list[dict]]:
    """Bounded real search for 1–3 lowercase ASCII letters (e.g., 'hi', 'cat', 'abc')."""
    alphabet = string.ascii_lowercase
    length = len(target)
    # Count exact index among lengths 1..length
    attempts = 0
    for L in range(1, length):
        attempts += 26 ** L

    # Base-26 offset for target
    offset = 0
    for ch in target:
        offset = offset * 26 + alphabet.index(ch)
    target_attempt = attempts + offset + 1

    def index_to_word(idx_zero_based: int) -> str:
        rem = idx_zero_based
        for L in range(1, 4):
            count = 26 ** L
            if rem < count:
                chars = []
                val = rem
                for _ in range(L):
                    chars.append(alphabet[val % 26])
                    val //= 26
                return "".join(reversed(chars))
            rem -= count
        return target

    max_frames = 22
    positions = sorted({
        int(round(i * ((target_attempt - 1) / max(max_frames - 1, 1))))
        for i in range(max_frames)
    })
    if positions[-1] != target_attempt - 1:
        positions.append(target_attempt - 1)

    frames = []
    for pos in positions:
        guess = index_to_word(pos)
        is_hit = (pos == target_attempt - 1)
        frames.append({
            "attempt": pos + 1,
            "candidate": guess,
            "status": "MATCH (Password Found!)" if is_hit else "no_match",
        })
    return True, target_attempt, frames


def _find_in_dictionary_and_rules(target: str, allow_rules: bool = True) -> tuple[bool, int, str, list[dict]]:
    """Bounded search over our small educational wordlist + optional simple suffix/case rules."""
    target_lower = target.lower()
    attempt = 0
    seen_preview: list[tuple[int, str]] = []

    # 1. Plain wordlist check first
    for word in SAMPLE_WEAK_WORDLIST:
        attempt += 1
        seen_preview.append((attempt, word))
        if word.lower() == target_lower:
            return True, attempt, "common_wordlist", _sample_trace(seen_preview, attempt, word if word == target else target)

    # 2. Simple rule variations (e.g., Cat123, Summer2026!, Alex@123, BANANA!)
    if allow_rules:
        for word in SAMPLE_WEAK_WORDLIST:
            base_variants = (word.lower(), word.capitalize(), word.upper())
            for base in base_variants:
                for suffix in SIMPLE_RULE_SUFFIXES:
                    if suffix == "" and base == word.lower():
                        continue
                    candidate = f"{base}{suffix}"
                    attempt += 1
                    if len(seen_preview) < 1500:
                        seen_preview.append((attempt, candidate))
                    if candidate.lower() == target_lower:
                        if seen_preview[-1][0] != attempt:
                            seen_preview.append((attempt, candidate))
                        return True, attempt, "rule_variation", _sample_trace(seen_preview, attempt, target)

    return False, attempt, "not_in_list", _sample_trace(seen_preview[:24], -1, "")


def run_brute_force_simulation(
    sample_password: str,
    mode: str = "auto",
    attack_method: str = "auto",
    complexity_label: str = "auto",
) -> dict:
    """Run a super-clear, safe, bounded educational simulation that CAN find weak/simple passwords."""
    sample_password = (sample_password or "")[:64]
    if not sample_password:
        raise ValueError("Please enter a fictional sample password (never use a real password).")

    if attack_method not in ATTACK_METHODS:
        attack_method = "auto"

    method_info = ATTACK_METHODS[attack_method]
    profile = analyze_password_profile(sample_password)

    # Choose effective rate for math estimates
    effective_rate = method_info["rate_per_sec"]
    avg_log10_guesses = max(0.0, profile["log10_search_space"] - math.log10(2))
    log10_seconds_fast = avg_log10_guesses - math.log10(effective_rate)
    log10_seconds_slow = avg_log10_guesses - math.log10(10)
    log10_seconds_online = avg_log10_guesses - math.log10(5 / 60)

    matched = False
    find_method = "too_strong"
    attempts_executed = 0
    simulated_attempts_log = []

    is_short_pin = sample_password.isdigit() and 1 <= len(sample_password) <= 4
    is_short_alpha = sample_password.isascii() and sample_password.isalpha() and sample_password.islower() and 1 <= len(sample_password) <= 3

    # Step 1: Respect 'weak' / 'auto' / 'dictionary' / 'hybrid' / 'exhaustive' gracefully so it finds simple samples!
    if mode != "strong":
        if is_short_pin:
            matched, attempts_executed, simulated_attempts_log = _find_numeric_pin(sample_password)
            find_method = "numeric_pin_bruteforce"
        elif attack_method in {"auto", "dictionary", "hybrid"}:
            matched, attempts_executed, find_method, simulated_attempts_log = _find_in_dictionary_and_rules(
                sample_password,
                allow_rules=(attack_method != "dictionary" or True),
            )
            if not matched and is_short_alpha:
                matched, attempts_executed, simulated_attempts_log = _find_short_alpha(sample_password)
                find_method = "short_alpha_bruteforce"
        elif is_short_alpha:
            matched, attempts_executed, simulated_attempts_log = _find_short_alpha(sample_password)
            find_method = "short_alpha_bruteforce"
        else:
            # Try tiny dictionary quickly even on exhaustive mode for beginner clarity
            matched, attempts_executed, find_method, simulated_attempts_log = _find_in_dictionary_and_rules(sample_password, allow_rules=True)
    else:
        # Even in 'strong' comparison mode, if user explicitly typed a tiny weak demo word/PIN, still catch it!
        if is_short_pin:
            matched, attempts_executed, simulated_attempts_log = _find_numeric_pin(sample_password)
            find_method = "numeric_pin_bruteforce"
        else:
            matched, attempts_executed, find_method, simulated_attempts_log = _find_in_dictionary_and_rules(sample_password, allow_rules=True)

    # If still NOT found, produce a clean bounded "gave up — too strong" preview
    if not matched:
        sample_probes = [
            "aA1!••••", "k9#M••••", "Q2$p••••", "xR7%••••", "mL4@••••",
            "Z8&v••••", "tN3*••••", "pW6!••••", "bK1^••••", "hJ5$••••",
        ]
        simulated_attempts_log = [
            {"attempt": idx, "candidate": p, "status": "stopped_too_strong"}
            for idx, p in enumerate(sample_probes, start=1)
        ]
        find_method = "too_strong"

        # Make headline friendly & obvious
        headline = "Simulator Stopped — Password Too Strong!"
        explanation = (
            f"Good news! Our safe simulator checked common words, simple rules, and short patterns — "
            f"and could NOT find your password. With {profile['length']} characters from a "
            f"{profile['charset_size']}-character pool, there are {profile['search_space_display']} possible "
            f"combinations. Even trying {method_info['guesses_per_second_label']}, guessing it on average "
            f"would take {_format_duration_from_log10_seconds(log10_seconds_fast)}."
        )
        # Re-adjust displayed attempts count for strong demo clarity
        attempts_display_note = f"Stopped after {attempts_executed:,} safe demo checks (would need ~{profile['search_space_display']} total)"
        found_value = None
    else:
        # Make headline super crystal clear!
        if find_method == "numeric_pin_bruteforce":
            headline = f"PIN Found in {attempts_executed:,} Tries!"
            explanation = (
                f"Because your sample is a short {len(sample_password)}-digit number, the simulator simply counted "
                f"up from {'0' * len(sample_password)} until it hit '{sample_password}' on attempt #{attempts_executed:,}. "
                f"A real computer tries thousands of PINs per second — which is why short PINs need lockout limits and MFA."
            )
        elif find_method == "short_alpha_bruteforce":
            headline = f"Short Password Found in {attempts_executed:,} Tries!"
            explanation = (
                f"Using only lowercase letters with length {len(sample_password)}, there are very few combinations. "
                f"The simulator stepped through combinations one by one and found '{sample_password}' on attempt #{attempts_executed:,}."
            )
        elif find_method == "rule_variation":
            headline = f"Pattern Found in {attempts_executed:,} Tries!"
            explanation = (
                f"Even with a capital letter, number, or symbol added, attackers automatically test simple tricks "
                f"like 'word + 123', 'Word + 2026', or 'word!'. Our simulator matched '{sample_password}' on attempt #{attempts_executed:,}."
            )
        else:
            headline = f"Common Password Found in {attempts_executed:,} Tries!"
            explanation = (
                f"Attackers don't guess randomly first — they try lists of popular passwords immediately! "
                f"'{sample_password}' matched entry #{attempts_executed:,} in our tiny educational dictionary."
            )

        attempts_display_note = f"Found on attempt #{attempts_executed:,} of the bounded demo search"
        found_value = sample_password

    # Simple side-by-side comparison curve (length vs time)
    comparison_lengths = [4, 6, 8, 10, 12, 14, 16]
    charset = max(profile["charset_size"], 26)
    comparison_curve = []
    for L in comparison_lengths:
        log10_sec = max(-3.0, L * math.log10(charset) - math.log10(2) - math.log10(effective_rate))
        comparison_curve.append({
            "length": f"{L} chars",
            "log10_seconds": round(log10_sec, 2),
            "label": _format_duration_from_log10_seconds(log10_sec),
        })

    return {
        "mode": mode,
        "find_method": find_method,
        "headline": headline,
        "found_value": found_value,
        "complexity_selected": complexity_label,
        "attack_method": method_info,
        "sample_preview": _mask_sample_preview(sample_password),
        "matched_in_demo_list": matched,
        "attempts_executed": attempts_executed,
        "attempts_display_note": attempts_display_note,
        "max_demo_attempts": len(simulated_attempts_log),
        "simulated_attempts": simulated_attempts_log,
        "profile": profile,
        "time_estimates": {
            "offline_fast_hash": _format_duration_from_log10_seconds(log10_seconds_fast),
            "offline_slow_scrypt": _format_duration_from_log10_seconds(log10_seconds_slow),
            "online_rate_limited": _format_duration_from_log10_seconds(log10_seconds_online),
        },
        "comparison_curve": comparison_curve,
        "explanation": explanation,
        "safety_note": "Educational local simulation only. No external accounts, networks, or real credentials were targeted or stored.",
    }
