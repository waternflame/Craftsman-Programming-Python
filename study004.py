"""
Python의 제어문과 반복분

1) if / elif / else
Python에서는 C / Java와 다르게 중괄호를 쓰지 않고 들여쓰기로 코드 블록을 구분하는 것에 유의한다.
n = 10
if n > 10:
    print("A")
elif n == 10:
    print("B")
else:
    print("C")
위 코드에서는 n == 10이므로 "B"가 출력된다.
if는 한번만 참인 블록이 실행되고 나머지는 건너뛴다.

2) for
리스트, 문자열, range() 등 순회 가능한(iterable) 객체를 돌 때 사용한다.
for i in [1, 2, 3]:
    print(i)

문자열 순회 예시
for ch in "ABC":
    print(ch)

3) range
range()는 연속된 정수들의 범위를 만들어 내는 함수이다. 끝 값은 포함되지 않는다.
for i in range(3):
    print(i)
[출력 결과]
0 1 2

4) while
조건이 참인 동안 계속 반복하는 문법이다.
n = 3
while n > 0:
    print(n)    # 3 2 1

5) 리스트 / 딕셔너리 내포(Comprehension)
내포는 반복문을 간단하게 줄여 리스트나 딕셔너리를 한 줄로 생성하는 문법이다.
값을 모아서 새 리스트를 만들 때 매우 유용하다.

기본 형태
[표현식 for 변수 in 리스트]

리스트 내포 예시
squares = [x**2 for x in range(1, 6)]
출력 결과 : [1, 4, 9, 16, 25]

코드 해설 : 1 부터 5까지 숫자를 꺼내 x에 대입해 제곱한 값을 리스트에 모은다.
일반 for 문으로 쓸 경우에는 아래와 같이 작성할 수 있다.
squares = []
for x in range(1, 6):
    squares.append(x**2)

조건 추가
[x for x in range(6) if x % 2 == 0]
출력 결과 : [0, 2, 4]

풀이 : range(6)에서 0부터 5까지 숫자를 하나씩 꺼내고, x % 2 == 0 조건(2로 나눈 나머지가 0, 즉 짝수)을 검사한다.
조건에 맞는 0, 2, 4만 (x) 리스트에 추가한다.
일반 for 문으로 쓸 경우에는 아래와 같이 작성할 수 있다.
result = []
for x in range(1, 6):
    if x % 2 == 0:
        result.append(x)

중첩 반복문도 가능
[(i, j) for i in range(2) for j in range(3)]
출력 결과 : [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]

풀이 : 바깥쪽 i가 0일 때, 안쪽 j가 0, 1, 2를 순회하며 (0, 0), (0, 1), (0, 2)를 만든다.
바깥쪽 i가 1일 때, 안쪽 j가 0, 1, 2를 순회하며 (1, 0), (1, 1), (1, 2)를 만든다.
일반 for 문으로 쓸 경우에는 아래와 같이 작성할 수 있다.
pairs = []
for i in range(2):
    for j in range(3):
        pairs.append((i, j))

내포(Comprehension) : Python 코드를 작성할 때 복잡한 for 루프 대신 내포를 사용하면
코드가 훨씬 간결하고 명료해져 가독성이 좋아지고 내부적으로도 최적화되어 효율성이 증가한다.
"""