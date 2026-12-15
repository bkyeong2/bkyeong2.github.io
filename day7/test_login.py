import pytest
from login import login   #login파일에있는 login함수 가져오기 

@pytest.mark.parametrize("user_id, password, expected",[
    ("admin", "1234", True),
    ("admin", "5678", False),
    ("guest", "1111", False),
    ("guest", "1234", False),
    ("admin", "abcd", False),
    ("","",False)
])

def test_login(user_id, password,expected):
    assert login(user_id, password)==expected