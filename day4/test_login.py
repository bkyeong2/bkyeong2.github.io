#실제 로그인 기능 검증 파일
#성공2 실패1 구현
from login import login

def test_login_success():
    assert login("admin","1234")==True  # assert <<< 내가 예상한 결과와 실제 결과가 같은지 확인하는 명령어 


def test_login_fail():
    assert login("guest","1111")==False


def test_guest_login():
    assert login("guest","1111")==False

def test_guset_login():
    assert login("guest","1234")==False