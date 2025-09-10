import kivy
from kivy.app import Builder
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.clock import Clock

class StopWatchView(Widget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ClearTime()
        self.__timer = None

    def StartClick(self):
        if(self.__timer == None):
            self.__timer = Clock.schedule_interval(self.UpdateTime, 0.01)

    def StopClick(self):
        if(self.__timer != None):
            Clock.unschedule(self.__timer)
            self.__timer = None        

    def ResetClick(self):
        self.StopClick()
        self.ClearTime()

    def ClearTime(self):
        self.__centisec = 0
        self.__sec = 0
        self.__min = 0
        self.RefreshView()

    def UpdateTime(self, dt):
        self.__centisec += 1
        
        if(self.__centisec == 100):
            self.__centisec = 0
            self.__sec += 1

            if(self.__sec == 60):
                self.__sec = 0
                self.__min += 1

        self.RefreshView()

    def RefreshView(self):
        # update this later
        update_str = f"{self.__min:02d}:{self.__sec:02d}:{self.__centisec:02}"
        
        self.ids["lblTime"].text = update_str

class StopWatchApp(App):
    def build(self): 
        return StopWatchView()
    
if __name__ == "__main__":
    Builder.load_file('front_end.kv')
    StopWatchApp().run()