from nicegui import ui

from datadb import simpan_data


ui.label("system record")



nama = ui.input('nama')
phone = ui.input('phone')
jenama = ui.input('jenama')
model = ui.input('model')
masalah = ui.input('masalah')

def simpan():
    simpan_data(nama.value, 
                phone.value, 
                jenama.value, 
                model.value, 
                masalah.value
                )
    ui.notify("Data telah disimpan", color="green")

ui.button('simpan', on_click=simpan)

ui.run(host="0.0.0.0",port=8080)
