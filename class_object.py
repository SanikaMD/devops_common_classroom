
class a:
	def sound(self):
		print("hello its my sound") #class


class b:
	def sound2(self):
		print("hello its my sound2") #class

class c(a,b):
	def sound3(self):
		print("hello its my sound2") #class
#object 


sanika=c()
sanika.sound()
sanika.sound2()
sanika.sound3()
