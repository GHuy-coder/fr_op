from guizero import App, Text

cua_so = App("cửa sổ")
chu = Text(cua_so, "Tôi tên là Gia Huy")
chu2 = Text(cua_so, "Học GUI thật thú vị!")
chu.size = 25
chu2.size =20
chu.text_color = "darkblue"
chu2.text_color = "blue"

cua_so.display()