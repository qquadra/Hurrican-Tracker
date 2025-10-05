import turtle
import pandas as pd

#hello
def irma_setup():
    """Creates the Turtle and the Screen with the map background
       and coordinate system set to match latitude and longitude.

       :return: a tuple containing the Turtle and the Screen

       DO NOT CHANGE THE CODE IN THIS FUNCTION!
    """
    import tkinter
    turtle.setup(965, 600)  # set size of window to size of map

    wn = turtle.Screen()
    wn.title("Hurricane Irma")

    # kludge to get the map shown as a background image,
    # since wn.bgpic does not allow you to position the image
    canvas = wn.getcanvas()
    turtle.setworldcoordinates(-90, 0, -17.66, 45)  # set the coordinate system to match lat/long

    map_bg_img = tkinter.PhotoImage(file="images/atlantic-basin.png")

    # additional kludge for positioning the background image
    # when setworldcoordinates is used
    canvas.create_image(-1175, -580, anchor=tkinter.NW, image=map_bg_img)

    t = turtle.Turtle()
    wn.register_shape("images/hurricane.gif")
    t.shape("images/hurricane.gif")

    return (t, wn, map_bg_img)


def irma():
    """Animates the path of hurricane Irma
    """
    (t, wn, map_bg_img) = irma_setup()
    file = open('irma.csv')

    data = []
    # wind = file['Wind'].values
    lines = file.readlines()
    lines= lines [1:] #creates nre list not including index
    # new_lines = lines.split('\t')

    for line in lines:
      current = line.strip().split(',')
      if len(current)>= 5:
        lat= float(current[2])
        lon= float(current[3])
        wind = int(current[4])

        item = [lat, lon ,wind]
        data.append(item)

    # for line in lines:
    #   new_lines = lines.split('\t').append(a)
    #   a[2:4:1].append(b)
    ###???
    # category = 0 #sets it orig at 0
    t.penup() #to start
#t.pensize to change thickness
    for item in data:
        lat, lon, wind =item
        if wind >= 157:
            category = 5       #red
            t.color('Red')
            t.pensize(5)            #t.width , t.pensize??
        elif wind>=130 and wind<=156:
            category = 4       #orange
            t.color('Orange')
            t.pensize(4)
        elif wind>=111 and wind<=129:
            category = 3       #yellow
            t.color('Yellow')
            t.pensize(3)
        elif wind>=96 and wind<=110:
            category = 2       #green
            t.color('Green')
            t.pensize(2)
        elif wind>=74 and wind<=95:
            category = 1       #blue
            t.color('Blue')
            t.pensize(1)
        else:
            category = ''  #white      #says to put no text if not hurricane winds
            t.color('White')
            t.pensize(0)
        #return category
        t.goto(lon,lat)
        t.pendown() #to stop
        t.write(category,align='center',font=('Comic Sans',12,'normal'))
    wn.mainloop()

if __name__ == "__main__":
  irma()
