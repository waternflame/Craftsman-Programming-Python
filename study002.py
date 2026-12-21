"""
Python 변수

Python에서는 자료형을 따로 선언하지 않고, 변수 이름에 곧바로 값을 할당해서 사용한다.
x = 10      # int (정수)
y = 3.14    # float (실수)
z = "Hi"    # str (정수형)
변수명은 숫자로 시작할 수 없다. 1a (X), a1 (O)
변수명은 공백을 포함할 수 없다. user name (X), user_name (O)

1) 숫자형(int, float)
a = 10
b = 3.14
print(type(a))    # type() 함수로 변수의 자료형 확인
print(type(b))
[출력 결과]
<class 'int'>
<class 'float'>

2) 문자열(str)
Python 문자열은 작은따옴표(')와 큰따옴표(") 모두 사용 가능하다.
s = "Hello"
print(s[0])    # 0번째 문자
print(s[1:3])    # 1 이상 3 미만 슬라이싱
[출력 결과]
H
el
Python 문자열은 immutable(불변)이라서 s[0] = "h" 같이 특정 문자만 직접 바꾸는 것은 불가능하다.

3) 불(bool)
논리값을 나타내는 자료형으로, 값은 True 또는 False 두 가지뿐이다.
flag = True
print(flag, type(flag))
[출력 결과]
True <class 'bool'>
비교 연산(>, <, == 등)과 논리 연산(and, or, not)의 결과도 모두 bool 형이다.
"""