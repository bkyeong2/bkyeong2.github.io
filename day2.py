#day2 함수와 리스트를 활용한 로그인 테스트 자동화
#for문, 언패킹, 리스트 활용

# def say_hello():           #def = 함수
#     print("안녕하세요")

# say_hello()



# def login_test():
#     print("로그인 테스트 시작")
#     print("로그인 테스트 종료")

# login_test()
# login_test()                          #함수가 두번츌력된다(두번호출했기때문) login_test()안에 넣어둔 출력값 로그인테스트시작 로그인테스트종료 
#                                        각 한줄씩 두번 총네번출력


# 2. 매개변수

# def bk(name):                                # name<<매개변수 bk("보경")이라했으면 name에 보경이 들어가는거임
#     print(name+"님 안녕")

# bk("보경")
# bk("보갱")


# 2-1 매개변수 활용

# def login_test(id, password):
#     print("아이디",id)
#     print("비밀번호",password)

# login_test("admin","1234")                      #파이썬은 들여쓰기(줄맞춤으로 코드영역을 구분한다)
# login_test("user","5678")


#3. 테스트 함수 만들기(로그인 검증)

# def login(id,pw):                            (로그인 검증함수)

#     if id == "admin" and pw == "1234":        비밀번호 admin 패스워드1234설정
#         return True                           return : 함수가 계산하거나 처리한 결과를 호출한 곳으로 돌려줌
#     else :
#         return False
    
# test_cases = [                               (테스트케이스)
#     ["admin", "1234",True],
#     ["admin", "2234",False],
#     ["adasd", "1234",False],
#     ["asdfg", "3234",False]
# ]

# for id, pw, expected in test_cases:          (테스트 실행) *** for 와 in을 같이쓰면 리스트안의 데이터를 하나씩 꺼내서 반복함 **
#                                             
#     actual = login(id,pw)

#     if actual == expected:                   actual= 함수에 대한 결과    expected = 실제함수를 실행해서 나온결과
#         print("pass")
#     else:
#         print("fail")
    

#예제 요구사항 login_test함수 그대로 사용, pass일때 아이디도 함께 출력, fail일때 아이디와 실제결과 출력
def login(id,pw):
    if id == "admin" and pw == "1234":
        return True
    else:
        return False


test_cases = [
    ["admin", "1234",False],
    ["admin", "2234",False],
    ["adasd", "1234",False],
    ["asdfg", "3234",False],
    ["guest", "1111",False]
 ]

for id, pw, expected in test_cases:

    actual = login(id,pw)

    if actual == expected:
        print(id + " : pass")      #id+ 추가함.
    else:
        print(id + " : fail")
