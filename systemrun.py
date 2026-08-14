from nicegui import ui

from datadb import simpan_data


ui.label("system record")



nama = ui.input('nama')
phone = ui.input('phone')
jenama = ui.input('jenama')
model = ui.input('model')
masalah = ui.input('masalah')

preview = ui.column().style("display:none")


def simpan():
    simpan_data(nama.value, 
                phone.value, 
                jenama.value, 
                model.value, 
                masalah.value
                )
    ui.notify("Data telah disimpan", color="green")
    ui.run_javascript("window.print()")

def papar():
    preview.clear()

    with preview:
        ui.label(f"Nama: {nama.value}")
        ui.label(f"Phone: {phone.value}")
        ui.label(f"Jenama: {jenama.value}")
        ui.label(f"Model: {model.value}")
        ui.label(f"Masalah: {masalah.value}")

        ui.button('Simpan dan Print', on_click=simpan)

    preview.style("display:block")


  

ui.button('papar', on_click=papar)

ui.run(host="0.0.0.0",port=8080) 
