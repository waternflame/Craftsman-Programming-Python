"""
Python의 자료형과 연산자

1) 리스트(List)
Python에서 가장 기본이 되는 순서 있는(sequence) 자료형으로, 여러 개의 데이터를 순서대로 저장할 수 있는 자료구조이다.
리스트 자료형의 특징은 다음과 같다.
1. 인덱스를 이용해 접근 가능하다. (0부터 시작)
2. 가변(mutable)형이다. (값 변경, 추가, 삭제 가능)
3. 서로 다른 자료형도 함께 저장 가능하다.
리스트와 주요 메서드 예시
fruits = ['apple', 'banana', 'mango']
fruits.append('orange')
fruits.remove('banana')
fruits[1] = 'grape'
[출력 결과]
['apple', 'grape', 'mango']

2) 튜플(Tuple)
리스트와 비슷하지만, 생성된 후 내용을 변경할 수 없는 불변 자료형이다.
소괄호 ()로 선언하며, 보통 읽기 전용 데이터나 데이터 보호가 필수한 경우 활용한다.
튜플 예시
person = ('Kim', 25, 'Seoul')
t = (1, 20, 3)
# t[1] = 2    # 오류 발생(튜플의 내용은 변경할 수 없음)

3) 딕셔너리(Dictionary)
키(key) - 값(value) 쌍으로 데이터를 저장하는 자료형이다. 순서보다는 고유한 키를 통해 값에 접근하는 구조이며 중괄호 {}로 선언한다.
student = {'name': 'Lee', 'age': 20, 'grade': 'A'}
student['age'] = 21    # 값 수정
student['major'] = 'CS'    # 키-값 추가
print(student.get('name'))    # name 키에 해당하는 값 얻기
[출력 결과]
Lee

4) 집합(Set)
중복을 허용하지 않고, 순서가 없는 자료형이다.
중괄호 {} 또는 set() 사용하고 수학의 집합 개념과 유사하며 중복 요소는 자동 제거하다
집합 연산 예시
a = {1, 2, 3}
b = {4, 5, 6}
print(a | b)
print(a & b)
[출력 결과]
{1, 2, 3, 4, 5}
{3}

5) 연산자(Operators) 정리
1. 산술 연산자
+ : 더하기 : 10 + 3 = 13
- : 빼기 : 10 - 3 = 7
* : 곱하기 : 10 * 3 = 30
/ : 나누기(실수) : 10 / 3 = 3.333...
// : 나누기(몫) : 10 // 3 = 3
% : 나머지 : 10 % 3 = 1
** : 거듭제곱 : 2 ** 3 = 8

2. 논리 연산자
and : 둘 다 참일때 True : True and False -> False
or : 둘 중 하나라도 참이면 True : True or False -> True
not : True <-> False 반전 : not True -> False

3. 멤버십 연산자
in : 포함된다 : 1 in [1, 2, 3] -> True
not in : 포함되지 않는다 : 4 not in [1, 2, 3] -> True

4. 식별 연산자(is / is not)
==는 값이 같은지 비교하고, is는 같은 객체(동일한 메모리 주소)인지 비교한다.
즉 is는 JavaScript의 ===와 비슷한 효과를 낸다.
[Python]
a = [1, 2]
b = a
c = [1, 2]
a is b    # True (b와 a는 같은 객체)
a is c    # False (값은 같지만 서로 다른 객체)
a == c    # True (값 비교는 같음)

[JavaScript]
let a = [1, 2];
let b = a;
let c = [1, 2];
a === b    // true (같은 배열 참조)
a === c    // false (다른 배열 객체)
a == c    // false (배열은 ==도 참조 비교)

5. 조건 연산자(삼항 연산자)
Python은 JavaScript의 a ? b : c 대신 다음과 같은 문법을 사용한다.
result = "짝수" if n % 2 == 0 else "홀수"
조건이 참이면 "짝수", 거짓이면 "홀수"가 result에 들어간다.

6. 자주 사용하는 연산자 패턴
1. 문자열 반복
"Hi" * 3    # "HiHiHi"
2. 리스트 연결
[1, 2] + [3, 4]    # [1, 2, 3, 4]
3. 리스트 반복
[0] * 4    # [0,0,0,0]
"""