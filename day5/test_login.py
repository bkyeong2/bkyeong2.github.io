import pytest
from login import login

@pytest.mark.parametrize("user_id, password, expected",[ # 테스트 데이터를 하나씩 바꿔 넣으면서 같은 테스트를 여러 번 실행해 주는 기능.
     ("admin", "1234", True),
    ("admin", "5678", False),
    ("guest", "1111", False),
    ("guest", "1234", False),
    ("","",False)
])

def test_login(user_id, password,expected):
    assert login(user_id, password)==expected