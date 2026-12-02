import sys

from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class SociosVistas(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Registro de Socios")
        self.resize(750, 650)
        self._crear_interfaz()

    def _crear_interfaz(self):
        contenedor = QWidget()
        columna = QVBoxLayout()

        titulo = QLabel("REGISTRO DE SOCIOS")
        columna.addWidget(titulo)

        formulario = QFormLayout()
        self.txt_cedula = QLineEdit()
        self.txt_cedula.setPlaceholderText("Ingrese la cédula")
        self.txt_nombre = QLineEdit()
        self.txt_nombre.setPlaceholderText("Ingrese el nombre")
        self.txt_direccion = QTextEdit()
        self.txt_direccion.setPlaceholderText("Ingrese la dirección")
        self.txt_direccion.setMaximumHeight(60)

        self.cmb_tipo_cuenta = QComboBox()
        self.cmb_tipo_cuenta.addItems(["Ahorros", "Corriente"])

        fila_genero = QHBoxLayout()
        self.rb_masculino = QRadioButton("Masculino")
        self.rb_femenino = QRadioButton("Femenino")
        fila_genero.addWidget(self.rb_masculino)
        fila_genero.addWidget(self.rb_femenino)

        formulario.addRow("Cédula:", self.txt_cedula)
        formulario.addRow("Nombre:", self.txt_nombre)
        formulario.addRow("Dirección:", self.txt_direccion)
        formulario.addRow("Tipo de cuenta:", self.cmb_tipo_cuenta)
        formulario.addRow("Género:", fila_genero)
        columna.addLayout(formulario)

        self.chk_terminos = QCheckBox("Acepto los términos y condiciones")
        columna.addWidget(self.chk_terminos)

        fila_botones = QHBoxLayout()
        self.btn_guardar = QPushButton("Guardar socio")
        self.btn_limpiar = QPushButton("Limpiar formulario")
        fila_botones.addWidget(self.btn_guardar)
        fila_botones.addWidget(self.btn_limpiar)
        columna.addLayout(fila_botones)

        self.tabla = QTableWidget(0, 5)
        self.tabla.setHorizontalHeaderLabels(
            ["Cédula", "Nombre", "Tipo de cuenta", "Género", "Dirección"]
        )
        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        columna.addWidget(self.tabla, 1)

        self.btn_guardar.clicked.connect(self.guardar_socio)
        self.btn_limpiar.clicked.connect(self.limpiar_formulario)

        contenedor.setLayout(columna)
        self.setCentralWidget(contenedor)

    def guardar_socio(self):
        cedula = self.txt_cedula.text().strip()
        nombre = self.txt_nombre.text().strip()

        if not cedula or not nombre:
            QMessageBox.warning(
                self, "Datos incompletos", "Ingrese la cédula y el nombre del socio."
            )
            return

        if not self.chk_terminos.isChecked():
            QMessageBox.warning(
                self,
                "Términos y condiciones",
                "Debe aceptar los términos y condiciones para guardar.",
            )
            return

        if self.rb_masculino.isChecked():
            genero = "Masculino"
        elif self.rb_femenino.isChecked():
            genero = "Femenino"
        else:
            genero = "No especificado"

        datos = [
            cedula,
            nombre,
            self.cmb_tipo_cuenta.currentText(),
            genero,
            self.txt_direccion.toPlainText().strip(),
        ]
        fila = self.tabla.rowCount()
        self.tabla.insertRow(fila)
        for columna, dato in enumerate(datos):
            self.tabla.setItem(fila, columna, QTableWidgetItem(dato))

        QMessageBox.information(
            self, "Socio guardado", "El socio se agregó a la tabla correctamente."
        )
        self.limpiar_formulario()

    def limpiar_formulario(self):
        self.txt_cedula.clear()
        self.txt_nombre.clear()
        self.txt_direccion.clear()
        self.cmb_tipo_cuenta.setCurrentIndex(0)
        self.rb_masculino.setChecked(False)
        self.rb_femenino.setChecked(False)
        self.chk_terminos.setChecked(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = SociosVistas()
    ventana.show()
    sys.exit(app.exec())