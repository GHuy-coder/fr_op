from guizero import App,Text



cuaso = App("Cửa sổ đầu tiên")
cuaso.width = 500
cuaso.height = 300
cuaso.bg = "#ffffff"
chu = Text(cuaso, "Chào mừng các bạn đén với PYB04")
chu.align = "bottom"
chu.text_color = "#00e5ff"
chu.size = 24

cuaso.display()