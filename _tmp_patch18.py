from pathlib import Path
import re
p=Path('backend/app/schemas.py')
s=p.read_text(encoding='utf-8')
pattern = r"    @field_validator\(\"preferred_duration\", mode=\"before\"\)\n    @classmethod\n    def normalize_preferred_duration\(cls, value: object\) -> object:.*?return mapping\.get\(lowered, text\)"
m=re.search(pattern, s, re.S)
if not m:
    print('NOT FOUND')
else:
    new = r"""    @field_validator("preferred_duration", mode="before")
    @classmethod
    def normalize_preferred_duration(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        text = value.strip()
        if not text:
            return None
        lowered = text.casefold().replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
        # normalize common mojibake / dash variants by collapsing to ascii-ish tokens
        compact = "-".join(lowered.replace("/", " ").replace("\u00e2", " ").replace("\u20ac", " ").replace("\u201c", " ").replace("\u201d", " ").replace("?", " ").split())
        # keep only simple chars for mapping
        simple = "".join(ch if (ch.isalnum() or ch in "- ") else " " for ch in compact)
        simple = "-".join(simple.split())
        mapping = {
            "less-than-1-month": "Less than 1 month",
            "1-3-months": "1-3 months",
            "3-6-months": "3-6 months",
            "6-12-months": "6-12 months",
            "more-than-12-months": "More than 1 year",
            "more-than-1-year": "More than 1 year",
            "flexible-self-paced": "Flexible / Self-paced",
            "self-paced": "Flexible / Self-paced",
        }
        canonical = {
            "less than 1 month": "Less than 1 month",
            "flexible / self-paced": "Flexible / Self-paced",
        }
        if simple in mapping:
            # return the canonical label used by this codebase's constants (may be mojibake in file)
            target = mapping[simple]
            # map to actual constant value present in LEARNING_DURATIONS when possible
            for opt in LEARNING_DURATIONS:
                norm = "-".join("".join(ch if (ch.isalnum() or ch in "- ") else " " for ch in opt.casefold().replace("\u2013","-").replace("\u2014","-").replace("\u2212","-")).split())
                if norm == simple or opt.casefold() == target.casefold():
                    return opt
            return target
        # direct match against existing options (handles mojibake stored values)
        for opt in LEARNING_DURATIONS:
            norm = "-".join("".join(ch if (ch.isalnum() or ch in "- ") else " " for ch in opt.casefold().replace("\u2013","-").replace("\u2014","-").replace("\u2212","-")).split())
            if norm == simple:
                return opt
        return canonical.get(lowered, text)"""
    p.write_text(s[:m.start()] + new + s[m.end():], encoding='utf-8')
    print('ok')
