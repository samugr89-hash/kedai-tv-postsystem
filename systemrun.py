from nicegui import ui

ui.label("system record")



nama = ui.input('nama')
phone = ui.input('phone')
jenama = ui.input('jenama')
model = ui.input('model')
masalah = ui.input('masalah')

ui.button('simpan',)

ui.run(host="0.0.0.0",port=8080)
