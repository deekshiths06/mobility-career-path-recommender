from pathlib import Path
p=Path('backend/app/schemas.py')
s=p.read_text(encoding='utf-8')
old = """class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    user_type: UserType
    created_at: str"""
new = old + """

class UserTypeUpdateRequest(BaseModel):
    model_config = ConfigDict(extra=\"forbid\")

    user_type: UserType"""
assert old in s
p.write_text(s.replace(old,new), encoding='utf-8')
print('ok')
