class stack:
  def __init__(self):
    self.s = []

  def length(self):
    return len(self.s)

  def push(self, val):
    self.s.insert(0,val)

  def peek(self):
    if len(self.s) == 0:
      raise Exception("Stack is Empty")
    else:
      return self.s[0]
  def printing(self):
    print(self.s)
    
  def pop(self):
    if len(self.s) == 0:
      raise Exception("Stack is Empty")
    else:
      return self.s.pop(0)

s = stack()
s.push(10)
s.push(20)
s.push(30)
s.printing()
print(s.length())
print(s.peek())
print(s.pop())
print(s.peek())
s.printing()