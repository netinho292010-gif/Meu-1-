"""class Myclass:
    x = 5


p1 = Myclass()
p2 = Myclass()
p3 = Myclass()

print(p1.x)
print(p2.x)
print(p3.x)"""

class Person:
  def __init__(self, name, age):
    self.name = name #O self.name serve como uma caixa, e o name(propriedade) serve para guardar algo dentro dela
    self.age = age

p = input(f"Digite seu nome: ") #Objeto
i = int(input(f"Digite sua idade: ")) #Objeto
pessoa = Person(p,i) #Pega os valores fornecidos nos inputs e guarda eles nas propriedades name e age respectivamente

print(f"Nome: {pessoa.name}") #Dá os resultados que foram pegos na propriedade que foram fornecidos pelo input
print(f"Idade: {pessoa.age}")