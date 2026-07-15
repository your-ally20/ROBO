#importing win32 clinet to connect the python to the terminal
import win32com.client
#calling the sapi voice function to speak 
speaker = win32com.client.Dispatch("SAPI.Spvoice")
speaker.speak (' im am your interpretter robo ')
while True:
  inp=input("write what you want to speak : ").strip().lower()
  if inp=="quit":
    break
  speaker.speak(inp)





