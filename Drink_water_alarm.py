from plyer import notification
from playsound import playsound
import time

for i in range(2):
    notification.notify(title = 'Drinking water Alarm' , message = "Please drink water , it keeps your body hyderated" , timeout=8)
    playsound("mixkit-warning-alarm-buzzer-991.wav")
    time.sleep(5)
    
