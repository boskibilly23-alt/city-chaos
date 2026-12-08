from random import randint, choice
from math import sin, cos, radians
from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle, Ellipse, Line
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

class CityGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.px, self.py, self.angle, self.speed = .5, .48, 0, 0
        self.steer = 0
        self.gas = self.brake = False
        self.traffic = [(randint(80,920)/1000, randint(0,1000)/1000, choice([-1,1])) for _ in range(10)]
        self.bind(size=self.draw, pos=self.draw)
        Clock.schedule_interval(self.update, 1/30)

    def update(self, dt):
        self.speed = min(180, self.speed+95*dt) if self.gas else max(0,self.speed-(200 if self.brake else 35)*dt)
        self.angle += self.steer*(35+self.speed*.15)*dt
        a = radians(self.angle)
        self.px = max(.04,min(.96,self.px+sin(a)*self.speed*dt/max(1,self.width)))
        self.py = max(.05,min(.95,self.py+cos(a)*self.speed*dt/max(1,self.height)))
        for i,(x,y,d) in enumerate(self.traffic):
            y += d*dt*.035
            if y < -.05: y=1.05
            if y > 1.05: y=-.05
            self.traffic[i]=(x,y,d)
        self.draw()

    def draw(self,*_):
        self.canvas.clear()
        w,h=self.size
        if not w or not h: return
        with self.canvas:
            Color(.15,.32,.17,1); Rectangle(pos=self.pos,size=self.size)
            Color(.25,.26,.28,1)
            for x in (.18,.48,.78): Rectangle(pos=(x*w,0),size=(.13*w,h))
            for y in (.22,.57,.86): Rectangle(pos=(0,y*h),size=(w,.12*h))
            Color(.9,.82,.55,1)
            for x in (.245,.545,.845):
                for yy in range(0,int(h),65): Line(points=[x*w,yy,x*w,yy+25],width=1.2)
            for y in (.28,.63,.92):
                for xx in range(0,int(w),65): Line(points=[xx,y*h,xx+25,y*h],width=1.2)
            for bx,by in ((.04,.04),(.34,.04),(.64,.04),(.04,.38),(.34,.38),(.64,.38),(.04,.72),(.34,.72),(.64,.72)):
                Color(.35,.37,.41,1); Rectangle(pos=(bx*w,by*h),size=(.10*w,.12*h))
                Color(.52,.55,.59,1); Rectangle(pos=(bx*w+.012*w,by*h+.012*h),size=(.076*w,.096*h))
            for x,y,d in self.traffic:
                Color(.82,.22,.15,1); Rectangle(pos=(x*w-.012*w,y*h-.02*h),size=(.024*w,.04*h))
            Color(.08,.62,.96,1); Ellipse(pos=(self.px*w-.025*w,self.py*h-.025*h),size=(.05*w,.05*h))
            a=radians(self.angle); Color(1,1,1,1)
            Line(points=[self.px*w,self.py*h,self.px*w+sin(a)*.045*w,self.py*h+cos(a)*.045*h],width=2)

class CityChaosApp(App):
    def build(self):
        root=FloatLayout()
        game=CityGame()
        root.add_widget(game)
        title=Label(text="CITY CHAOS LITE",bold=True,font_size="18sp",size_hint=(.5,.08),pos_hint={"x":.02,"top":.99},halign="left")
        root.add_widget(title)
        controls=BoxLayout(size_hint=(.68,.17),pos_hint={"right":.98,"y":.03},spacing=5)
        for text,down,up in [
            ("LEFT",lambda:setattr(game,"steer",-1),lambda:setattr(game,"steer",0)),
            ("RIGHT",lambda:setattr(game,"steer",1),lambda:setattr(game,"steer",0)),
            ("GAS",lambda:setattr(game,"gas",True),lambda:setattr(game,"gas",False)),
            ("BRAKE",lambda:setattr(game,"brake",True),lambda:setattr(game,"brake",False))]:
            b=Button(text=text,font_size="14sp")
            b.bind(on_press=lambda _,f=down:f(),on_release=lambda _,f=up:f())
            controls.add_widget(b)
        root.add_widget(controls)
        return root

if __name__ == "__main__":
    CityChaosApp().run()
