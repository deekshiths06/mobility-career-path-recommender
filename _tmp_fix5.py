from pathlib import Path
p=Path('backend/app/schemas.py')
s=p.read_text(encoding='utf-8')
old='''    @field_validator("band")
    @classmethod
    def validate_band(cls, value: str) -> str:
        legacy = {
            "Free learning only (₹0)": "Free learning only (₹0)",
            "Below ₹1,000": "Below ₹1,000",
        }
        value = legacy.get(value, value)
        if value not in BUDGET_BANDS:
            raise ValueError(f"Choose one of: {', '.join(BUDGET_BANDS)}")
        return value'''
new='''    @field_validator("band")
    @classmethod
    def validate_band(cls, value: str) -> str:
        text = str(value).strip()
        # tolerate legacy/garbled encodings from older saved profiles
        compact = "".join(ch.lower() for ch in text if ch.isalnum())
        legacy = {
            "freelearningonly0": "Free learning only (₹0)",
            "below1000": "Below ₹1,000",
            "10005000": "₹1,000–₹5,000",
            "500010000": "₹5,000–₹10,000",
            "1000025000": "₹10,000–₹25,000",
            "2500050000": "₹25,000–₹50,000",
            "above50000": "Above ₹50,000",
            "custombudget": "Custom budget",
        }
        if compact in legacy:
            return legacy[compact]
        if text not in BUDGET_BANDS:
            raise ValueError(f"Choose one of: {', '.join(BUDGET_BANDS)}")
        return text'''
if old not in s:
    print('MISS')
else:
    p.write_text(s.replace(old,new),encoding='utf-8')
    print('ok')
