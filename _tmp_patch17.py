from pathlib import Path
p=Path('backend/app/schemas.py')
s=p.read_text(encoding='utf-8')
old = """    @field_validator(\"preferred_duration\", mode=\"before\")
    @classmethod
    def normalize_preferred_duration(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        text = value.strip()
        if not text:
            return None
        lowered = text.casefold().replace(\" \", \"-\").replace(\"�?\"\", \"-\").replace(\"�?"\", \"-\")
        mapping = {
            \"less than 1 month\": \"Less than 1 month\",
            \"1-3 months\": \"1�?"3 months\", \"1�?"3 months\": \"1�?"3 months\",
            \"3-6 months\": \"3�?"6 months\", \"3�?"6 months\": \"3�?"6 months\",
            \"6-12 months\": \"6�?"12 months\", \"6�?"12 months\": \"6�?"12 months\",
            \"more than 12 months\": \"More than 1 year\", \"more than 1 year\": \"More than 1 year\",
            \"flexible / self-paced\": \"Flexible / Self-paced\", \"flexible/self-paced\": \"Flexible / Self-paced\", \"self-paced\": \"Flexible / Self-paced\",
        }
        return mapping.get(lowered, text)"""
if old not in s:
    print('NOT FOUND')
    # try to locate
    import re
    idx=s.find('def normalize_preferred_duration')
    print('idx', idx)
    print(repr(s[idx:idx+200]))
else:
    new = """    @field_validator(\"preferred_duration\", mode=\"before\")
    @classmethod
    def normalize_preferred_duration(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        text = value.strip()
        if not text:
            return None
        lowered = text.casefold().replace(\"�?"\", \"-\").replace(\"�?"\", \"-\").replace(\"\\u2013\", \"-\").replace(\"\\u2014\", \"-\")
        compact = \"-\".join(lowered.replace(\"/\", \" \").split())
        mapping = {
            \"less-than-1-month\": \"Less than 1 month\",
            \"1-3-months\": \"1�?"3 months\",
            \"3-6-months\": \"3�?"6 months\",
            \"6-12-months\": \"6�?"12 months\",
            \"more-than-12-months\": \"More than 1 year\",
            \"more-than-1-year\": \"More than 1 year\",
            \"flexible-self-paced\": \"Flexible / Self-paced\",
            \"self-paced\": \"Flexible / Self-paced\",
        }
        # also accept already-canonical values (including mojibake/correct en dash)
        canonical = {
            \"less than 1 month\": \"Less than 1 month\",
            \"flexible / self-paced\": \"Flexible / Self-paced\",
        }
        if compact in mapping:
            return mapping[compact]
        return canonical.get(lowered, text)"""
    p.write_text(s.replace(old, new), encoding='utf-8')
    print('ok')
