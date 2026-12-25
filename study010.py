"""
Python의 객체지향 프로그래밍(OOP)

Python에서도 Java, C++처럼 객체지향 프로그래밍을 지원하며 클래스와 객체를 이용해 코드 구조를 현실 세계처럼 모델링할 수 있다.
객체지향 프로그래밍으로 관련된 데이터(속성)와 기능(메서드)을 하나의 클래스로 묶어 재사용과 유지 보수성을 높일 수 있다.

1) 클래스(Class) 개요
1-1. 클래스(class) 기본 구조
Python에서 클래스는 class 키워드로 정의한다. 클래스는 객체를 찍어내는 설계도 역할을 한다.
class Person:
    pass

1-2. 생성자(init) - 인스턴스 초기화
생성자는 객체가 생성될 때 자동으로 호출되는 메서드가 초기 상태(속성 값)를 설정하며
Python에서는 __init__이라는 이름으로 사용한다.
class Person:
def __init__(self,name,age):
    self.name = name
    self.age = age
Python의 self는 Java의 this와 비슷한 역할을 한다.

1-3. 객체 생성(인스턴스)
클래스를 실제로 사용하기 위해서는 인스턴스(객체)를 생성해야 한다.
p1 = Person("Lee", 20)
print(p1.name, p1.age)
Person("Lee", 20)를 호출하면 __init__이 실행되어 self.name = "Lee", self.age = 20으로 초기화된다.
이렇게 만들어진 p1은 Person 클래스의 한 인스턴스로, 각 인스턴스는 독립된 name, age 값을 가진다.

1-4. 메서드(method) 정의
메서드는 클래스 안에 정의된 함수로 해당 객체가 수행할 수 있는 동작(기능)을 표현한다.
class Person:
    def __init__(self,name):
        self.name = name
    def greet(self):
        print("Hi, " + self.name)
p = Person("Lee")
p.greet()
[출력 결과] : Hi, Lee
메서드의 첫 번째 매개변수는 관례적으로 항상 self를 사용하며, 이를 통해 자기 자신의 속성(self, name)에 접근한다.
위 코드에서 p.greet()로 호출하면 self에는 p가 전달된다.
"""