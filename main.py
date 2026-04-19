while True:
    speed=int(input("Enter your internet speed in order to see whether you can stream games. "))
    if speed>=150:
        print("Your internet speed is very good. You can easily stream games.😃")
    elif speed>=100 and speed<150:
        print("Your internet speed is good. You can run most games.😀")
    elif speed>=50 and speed<100:
        print("Your internet speed is  alright. You can run lower quality games.😐")
    elif speed>=15 and speed<50:
        print("Your internet speed is okay. You may be able to run a few games. 😕")
    elif speed>=5 and speed<15:
        print("Your internet speed is not  ideal. You may want to get a better connection to play games. 🙁")
    elif speed>=1 and speed<5:
        print("Your internet is quite bad. You probably struggled to run this code, so playing games will be very difficult with this connection. ☹️")
    else:
        print("No internet connection. Unless you get one, the only game you'll be playing is the google dinosaur game.😔😢🦖")
    answer=input("Press enter to continue, or 0 to exit.")
    if answer=="0":
        break