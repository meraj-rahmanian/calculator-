#لیست وارد کردن ها 
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.floatlayout  import FloatLayout		
from kivy.uix.label import Label



#______________________________________


	
class Calculator(App):
	def dokmex(self, x):
		buttom=Button(text=str(x), background_color=(0.2, 0.3, 0.4, 1),font_size=100,size_hint=(None, None),size=(175, 120))
		buttom.bind(on_press=lambda instance, val=x: self.tiper(val))
		return buttom
	
	
	def dokmes(self, x):
		buttom=Button(text=str(x), background_color=(0, 0, 1,1),font_size=100,size_hint=(None, None),size=(175, 120))
		buttom.bind(on_press=lambda instance, val=x: self.tiper(val))
		return buttom
	

		
	
	def delt(self):
		self.namishgar.text=""
	
	def remove(self, m):
		if m !="":
			m=m[:-1]
			self.namishgar.text=m
		else :
			pass
			
		
	def tiper(self, tasvir):
		if self.namishgar.text in ["Error"]:
			self.delt()
		matn = self.namishgar.text
		self.namishgar.text = matn + str(tasvir)
		      
	def mos(self, x):
	      try:
	      	mo=x
	      	mo=mo.replace('×', '*')
	      	mo=mo.replace('÷', '/')
	      	mo2=eval(mo)
	      	self.namishgar.text=str(mo2)
	      except:
	      	self.namishgar.text="Error"
	
	
	
	def build(self):
		
		self.namishgar= Label(text="", font_size=80, size_hint=(0.8,0.8), pos_hint={"center_x":0.5, "center_y":0.6})
		
		layout= GridLayout(cols=3, padding=6, spacing=8, size_hint=(0.8, 0.8), pos_hint={"center_x": 0.4,"center_y": -0.07})
		
		layout2= GridLayout(cols=4, padding=6, spacing=8, size_hint=(0.8, 0.8), pos_hint={"center_x": 0.4,"center_y": 0.01})
		
		layout3= GridLayout(cols=1, padding=6, spacing=8, size_hint=(0.8, 0.8), pos_hint={"center_x": 1.16,"center_y": -0.07})
		root=FloatLayout()
		
		for x in (1, 2, 3, 4, 5, 6, 7, 8, 9, "+", "-", "×", "÷", "00", 0, '<-', 'c', '=', "."):
			if x in range(1, 10):
				buttom=self.dokmex(x)
				layout.add_widget(buttom)
			elif x in ("+", "-", "÷", "×"):
				buttom=self.dokmes(x)
				layout2.add_widget(buttom)
			elif x in ('.', 0, "00"):
				buttom=self.dokmex(x)
				layout.add_widget(buttom)
			elif x=='<-':
				buttomre=Button(text='<-', background_color=(0, 1, 0, 1),font_size=100,size_hint=(None, None),size=(175, 120))
				buttomre.bind(on_press=lambda instance: self.remove(self.namishgar.text))
				layout3.add_widget(buttomre)
			elif x=='c':
				buttom_c=Button(text='c', background_color=(0, 1, 0, 1),font_size=100,size_hint=(None, None),size=(175, 120))
				buttom_c.bind(on_press=lambda instance: self.delt())
				layout3.add_widget(buttom_c)
			elif x== '=':
				buttom_mos=Button(text='=', background_color=(0, 1, 0, 1),font_size=100,size_hint=(None, None),size=(175, 240))
				buttom_mos.bind(on_press=lambda instance: self.mos(self.namishgar.text))
				layout3.add_widget(buttom_mos)
				
			
			
			
			
		root.add_widget(self.namishgar)
		root.add_widget(layout)
		root.add_widget(layout2)
		root.add_widget(layout3)
		return root



#______________________________________

if __name__ == "__main__":
    Calculator().run()