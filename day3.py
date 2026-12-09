#딕셔너리  (dict)

#1. 테스트케이스를 리스트로 만듦

# test_cases={
#     ["admin","1234",True],
#     ["user", "5678",False]
# }

# 위 방식을 딕셔너리 사용하면

# test_case = {
#     "id":"admin",        아이디   
#     "pw": "1234",        비밀번호
#     "expected":True      예상결과
# }

# 값을 꺼낼 때 
# print(test_case["id"])
# print(test_case["pw"])
# print(test_case["expected"])

#2. 딕셔너리 여러개 사용하기

# test_cases = [
#     {
#         "id":"admin",
#         "pw":"1234",
#         "expected":True
#     },
#     {
#         "id":"admin",
#         "pw":"5678",
#         "expected":False
          
#     },
#     {
#         "id":"guest",
#         "pw":"1111",
#         "expected":False
#     }

# ]
# for test_case in test_cases:
#     print(test_case["id"])
#     print(test_case["expected"])

# pass_count = 0
# fail_count = 0

# pass_count = pass_count + 1
# fail_count = fail_count + 1

# print("PASS",pass_count)
# print("FAIL",fail_count)

# 1.로그인 함수
def login(id,pw):

    if id == "admin" and pw == "1234":
        return True
    else:
        return False

#2. 테스트 케이스

test_cases = [
    {"id":"admin","pw":"1234", "expected":True},
    {"id":"admin","pw":"2345", "expected":False},
    {"id":"guest","pw":"2345", "expected":True},
    {"id":"user","pw":"1234", "expected":False},
]

#3. 결과초기화
pass_count = 0
fail_count = 0

#4. 테스트 실행

for test_case in test_cases:

    actual = login(test_case["id"], test_case["pw"])

    if actual == test_case["expected"]:
        print(test_case["id"],": PASS")
        pass_count +=1
    else:
        print(test_case["id"],": FAIL")
        fail_count +=1

#5 결과 집계

total = pass_count + fail_count

print("------------------------")
print("전체 테스트:" , total)
print("PASS:",pass_count)
print("FAIL:",fail_count)
print("성공률:", (pass_count / total) * 100, "%")