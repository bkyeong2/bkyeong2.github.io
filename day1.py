# #요구사항 
# #user_id변수에 admin저장
# password변수에 1234저장
# 아이디가 admin이고 비밀번호가 1234라면 로그인 성공 출력
# 둘중 하나라도 틀리면 로그인실패출력

# 실행결과: 로그인 성공
# + 비밀번호를 5678로 변경시 로그인실패가 출력되도록 해보기#


username = "admin"
password = "1234"

if username =="admin" and password =="1234":
    print("로그인 성공")
else:
    print("로그인 실패")

test_case=[
    ["admin","1234"],
    ["admin","5678"],
    ["",""],
    ["admin","1234"]
]
for user_id, user_pw in test_case:  #파이썬은 리스트에서 데이터를 하나식 꺼내서 변수에 자동으로 넣어준다

    if user_id == "admin" and user_pw =="1234":
        print("PASS - 로그인 성공")    #PASS는 내가 예상한 결과되로 나왔는가 의미
    else:
        print("PASS - 로그인 실패")