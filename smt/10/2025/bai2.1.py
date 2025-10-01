from guizero import App, Text
#bai1
cua_so = App("Cửa sổ")
cua_so.width = 600
cua_so.height = 400
chu = Text(cua_so, "Luyện tập Bài 2")
chu.size = 20
#bai2
cua_so.bg = "lightblue"
chu2 = Text(cua_so, "Xin chào, tôi đang học GUIZERO")
chu2.size = 16
chu2.text_color = "red"

cua_so.display()