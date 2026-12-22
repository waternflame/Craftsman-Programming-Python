"""
Python의 인자와 매개변수(parameter)

1. 기본값 매개변수 : 함수에 전달되는 인자가 없을 때 사용할 기본값을 지정할 수 있다.
def greet(name = "Guest"):
    print("Hello", name)
greet()
greet("Kim")

[출력 결과]
Hello Guest
Hello Kim

2. 키워드 매개변수 : 함수를 호출할 때 매개변수 이름을 함께 명시해서 전달하는 방식이다.
이 방식을 사용하면 순서와 상관없이 인자를 줄 수 있다.
def info(name, age):
    print(name, age)

info(age = 20, name = "Lee")    # 순서는 상관 없다.

3. 가변 인자(*args) : 전달할 인자의 개수가 정해져 있지 않을 때 *args 형식으로 개수 제한없는 인자를 받을 수 있다.
이 인자들은 함수 안에서 튜플 형태로 사용된다.
def total(#nums):
    return sum(nums)
print(total(1, 2, 3))
print(total(10, 20, 30, 40))
[출력 결과]
6
100

4. 가변 키워드 인자(**kwargs) : 키 = 값 형태의 인자를 여러 개 받을 때는 **kwargs(Keyword Arguments)를 사용한다.
이 값들은 함수 내부에서 딕셔너리 형태로 사용된다.
def user_info(**data):
    print(data)
user_info(name = "Kim", age = 20)
인자의 이름이 유동적일 때, 옵션이 많을 때 유용하다.

5. 지역 변수(Local Variable) : 함수 안에서 선언된 변수는 그 함수 안에서만 유효하다.
def test():
    a = 10
test()
print(a)
[출력 결과] : 오류! 함수 밖에서는 a를 알 수 없다.

2. 전역 변수(Global Variable) : 함수 바깥에서 선언된 변수는 파일 전체(모듈 전체)에서 접근 가능하다.
함수 안에서 전역 변수의 값을 변경하려면 global 키워드를 사용해야 한다.
a = 5
def test():
    global a    # 전역 변수 a를 사용하겠다고 선언
    a = 20
test()
print(a)
[출력 결과] : 20
"""