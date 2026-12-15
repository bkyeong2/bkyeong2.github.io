def login(user_id, password):
    if user_id == "admin" and password == "1234":
        return True
    return False


def test_login_success():
    assert login("admin", "1234") == True  #assert검증한다.

def test_login_wrong_password():
    assert login("admin", "5678") == False  #하나의 테스트 함수 안에서 assert가 여러 개 있다면, 하나라도 실패하는 순간 그 테스트 함수 전체가 FAIL이됨

def test_login_wrong_id():
    assert login("guest", "1234") == False

def test_login_empty():
    assert login("", "") == False