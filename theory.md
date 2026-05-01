# Password Security Theory

## 1) Why Password Strength Matters

Attackers commonly use:

- **Brute force**: trying all combinations
- **Dictionary attacks**: trying known/common passwords
- **Credential stuffing**: reusing leaked password pairs from breaches
- **Pattern-based guessing**: exploiting human habits (`qwerty`, dates, repeated digits)

Strong password design increases attacker cost and reduces practical exploitability.

## 2) Entropy Concept (Practical View)

Entropy is an estimate of unpredictability.

For passwords, a common approximation is:

`Entropy ≈ Length * log2(CharacterSpace)`

Where:

- `Length`: number of characters
- `CharacterSpace`: estimated symbol pool used (lowercase, uppercase, digits, symbols, etc.)

Higher entropy generally implies higher brute-force resistance.

## 3) Why Common Password Detection Is Critical

Even long passwords can be weak if they are widely known (`password123`, `qwerty123`).
Attackers prioritize these candidates because they provide high success rates with low effort.

Defensive tools should always compare against curated high-risk password lists.

## 4) Pattern Risks

Human-generated passwords are often predictable:

- Sequential runs (`12345`, `abcdef`)
- Keyboard paths (`qwerty`, `asdfgh`)
- Repetition (`aaaa`, `1111`)
- Date fragments (`1998`, `2025`)

Pattern detection lowers false confidence in superficially complex passwords.

## 5) Strength Labels and Scoring

A practical scoring model combines:

- Length
- Character diversity
- Entropy thresholds
- Negative penalties for common passwords and risky patterns

This project maps scores to:

- `WEAK`   : 0-44
- `MEDIUM` : 45-74
- `STRONG` : 75-100

## 6) Security Best Practices Beyond This Tool

- Use unique passwords for every account
- Prefer password managers
- Enable multi-factor authentication (MFA)
- Rotate credentials after suspected compromise
- Monitor for breached credentials in threat-intel feeds
