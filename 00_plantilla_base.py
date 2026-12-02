# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QTableWidget,
                             QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(730, 600)

contenedor = QWidget()
columna = QVBoxLayout()
def guardar():
    if rb_masculino.isChecked():
        genero = "Masculino"
    elif rb_femenino.isChecked():
        genero = "Femenino"
    else:
        genero = "No seleccionado"

    datos = [
        txt_nombre.text(),
        txt_apellido.text(),
        txt_cedula.text(),
        txt_direccion.toPlainText(),
        cmbx_estadocivil.currentText(),
        genero,
        "Aceptado" if checkbox_terminos.isChecked() else "No aceptado",
    ]
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    for columna, dato in enumerate(datos):
        tabla.setItem(fila, columna, QTableWidgetItem(dato))

    QMessageBox.information(ventana, "Información guardada", "Los datos han sido guardados correctamente.")
    limpiar()

def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_direccion.clear()
    cmbx_estadocivil.setCurrentIndex(0)
    rb_masculino.setChecked(False)
    rb_femenino.setChecked(False)
    checkbox_terminos.setChecked(False)

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

lbl_Titulo = QLabel("Sistema de registro de personas")
columna.addWidget(lbl_Titulo)
formulario = QFormLayout()
lgenero = QHBoxLayout()
txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_cedula = QLineEdit()
txt_direccion = QTextEdit()
txt_direccion.setMaximumHeight(100)
btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")
botones = QHBoxLayout()
cmbx_estadocivil = QComboBox()
cmbx_estadocivil.addItems(["Seleccione una opcion: " , "Soltero", "Casado", "Divorciado", "Viudo"])
rb_masculino = QRadioButton("Masculino")
rb_femenino = QRadioButton("Femenino")
checkbox_terminos = QCheckBox("Acepto los términos y condiciones")
tabla = QTableWidget()
tabla.setColumnCount(7)
tabla.setHorizontalHeaderLabels(["Nombre", "Apellido", "Cédula", "Dirección", "Estado civil", "Género", "Términos y condiciones"])

btn_guardar.clicked.connect(guardar)
btn_limpiar.clicked.connect(limpiar)

formulario.addRow(QLabel("Nombre:"), txt_nombre)
formulario.addRow(QLabel("Apellido:"), txt_apellido)
formulario.addRow(QLabel("Cédula:"), txt_cedula)
formulario.addRow(QLabel("Dirección:"), txt_direccion)
formulario.addRow(QLabel("Estado civil:"), cmbx_estadocivil)


columna.addLayout(formulario)
botones.addWidget(btn_guardar)
botones.addWidget(btn_limpiar)
columna.addLayout(botones)
lgenero.addWidget(rb_masculino)
lgenero.addWidget(rb_femenino)
formulario.addRow(QLabel("Género:"), lgenero)
columna.addWidget(checkbox_terminos)
columna.addWidget(tabla)
# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
