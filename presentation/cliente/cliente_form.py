from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox,
    QTableWidget,
    QTableWidgetItem,
    QFrame
)

from application.cliente.registrar_cliente import RegistrarCliente
from application.cliente.listar_clientes import ListarClientes
from application.cliente.actualizar_cliente import ActualizarCliente
from application.cliente.eliminar_cliente import EliminarCliente
from infrastructure.repositorios.cliente_repositorio import ClienteRepository


class ClienteForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestión de Clientes")
        self.setGeometry(200, 200, 1100, 650)

        self.repositorio = ClienteRepository()
        self.registrar_cliente = RegistrarCliente(self.repositorio)
        self.listar_clientes = ListarClientes(self.repositorio)
        self.actualizar_cliente = ActualizarCliente(self.repositorio)
        self.eliminar_cliente = EliminarCliente(self.repositorio)

        self.cliente_id_seleccionado = None

        self.label_nombre = QLabel("Nombre:")
        self.input_nombre = QLineEdit()

        self.label_telefono = QLabel("Teléfono:")
        self.input_telefono = QLineEdit()

        self.label_correo = QLabel("Correo:")
        self.input_correo = QLineEdit()

        self.label_ocupacion = QLabel("Ocupación:")
        self.input_ocupacion = QLineEdit()

        self.boton_guardar = QPushButton("Guardar")
        self.boton_actualizar = QPushButton("Actualizar")
        self.boton_eliminar = QPushButton("Eliminar")
        self.boton_limpiar = QPushButton("Limpiar")

        self.boton_guardar.clicked.connect(self.guardar_cliente)
        self.boton_actualizar.clicked.connect(self.actualizar_cliente_ui)
        self.boton_eliminar.clicked.connect(self.eliminar_cliente_ui)
        self.boton_limpiar.clicked.connect(self.limpiar_campos)

        self.tabla_clientes = QTableWidget()
        self.tabla_clientes.setColumnCount(5)
        self.tabla_clientes.setHorizontalHeaderLabels(
            ["ID", "Nombre", "Teléfono", "Correo", "Ocupación"]
        )
        self.tabla_clientes.cellClicked.connect(self.cargar_cliente_desde_tabla)

        # Layout principal horizontal: sidebar + contenido
        layout_principal = QVBoxLayout()

        # Sidebar

        # Contenido derecho

        # Header
        header = QLabel("Gestión de Clientes")
        header.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 10px;")

        # Tarjeta formulario
        form_card = QFrame()
        form_layout = QVBoxLayout()

        form_layout.addWidget(self.label_nombre)
        form_layout.addWidget(self.input_nombre)

        form_layout.addWidget(self.label_telefono)
        form_layout.addWidget(self.input_telefono)

        form_layout.addWidget(self.label_correo)
        form_layout.addWidget(self.input_correo)

        form_layout.addWidget(self.label_ocupacion)
        form_layout.addWidget(self.input_ocupacion)

        layout_botones = QHBoxLayout()
        layout_botones.addWidget(self.boton_guardar)
        layout_botones.addWidget(self.boton_actualizar)
        layout_botones.addWidget(self.boton_eliminar)
        layout_botones.addWidget(self.boton_limpiar)

        form_layout.addLayout(layout_botones)
        form_card.setLayout(form_layout)

        # Tarjeta tabla
        table_card = QFrame()
        table_layout = QVBoxLayout()

        table_title = QLabel("Directorio de Clientes")
        table_title.setStyleSheet("font-size: 16px; font-weight: bold;")

        table_layout.addWidget(table_title)
        table_layout.addWidget(self.tabla_clientes)

        table_card.setLayout(table_layout)

        # Ensamblar contenido derecho

        # Ensamblar ventana completa
        layout_principal.addWidget(header)
        layout_principal.addWidget(form_card)
        layout_principal.addWidget(table_card)
        self.setLayout(layout_principal)

        # Estilos generales
        self.setStyleSheet("""
            QWidget {
                background-color: #f5f6fa;
                font-size: 13px;
            }

            QFrame {
                background-color: white;
                border-radius: 10px;
                padding: 10px;
            }

            QPushButton {
                background-color: #4a6cf7;
                color: white;
                padding: 8px;
                border-radius: 6px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #3b5de0;
            }

            QLineEdit {
                padding: 8px;
                border: 1px solid #dcdde1;
                border-radius: 6px;
                background-color: #ffffff;
            }

            QTableWidget {
                background-color: white;
                border: 1px solid #dcdde1;
                border-radius: 8px;
                gridline-color: #ecf0f1;
            }

            QLabel {
                color: #2f3640;
            }
        """)

        self.cargar_tabla_clientes()

    def guardar_cliente(self):
        try:
            cliente_guardado = self.registrar_cliente.ejecutar(
                self.input_nombre.text(),
                self.input_telefono.text(),
                self.input_correo.text(),
                self.input_ocupacion.text()
            )

            QMessageBox.information(
                self,
                "Éxito",
                f"Cliente guardado correctamente: {cliente_guardado.nombre}"
            )

            self.limpiar_campos()
            self.cargar_tabla_clientes()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def cargar_tabla_clientes(self):
        clientes = self.listar_clientes.ejecutar()
        self.tabla_clientes.setRowCount(len(clientes))

        for fila, cliente in enumerate(clientes):
            self.tabla_clientes.setItem(fila, 0, QTableWidgetItem(str(cliente.id)))
            self.tabla_clientes.setItem(fila, 1, QTableWidgetItem(cliente.nombre))
            self.tabla_clientes.setItem(fila, 2, QTableWidgetItem(cliente.telefono))
            self.tabla_clientes.setItem(fila, 3, QTableWidgetItem(cliente.correo))
            self.tabla_clientes.setItem(fila, 4, QTableWidgetItem(cliente.ocupacion))

        self.tabla_clientes.resizeColumnsToContents()

    def cargar_cliente_desde_tabla(self, fila, columna):
        self.cliente_id_seleccionado = int(self.tabla_clientes.item(fila, 0).text())
        self.input_nombre.setText(self.tabla_clientes.item(fila, 1).text())
        self.input_telefono.setText(self.tabla_clientes.item(fila, 2).text())
        self.input_correo.setText(self.tabla_clientes.item(fila, 3).text())
        self.input_ocupacion.setText(self.tabla_clientes.item(fila, 4).text())

    def actualizar_cliente_ui(self):
        try:
            if self.cliente_id_seleccionado is None:
                raise ValueError("Seleccione un cliente de la tabla para actualizar.")

            self.actualizar_cliente.ejecutar(
                self.cliente_id_seleccionado,
                self.input_nombre.text(),
                self.input_telefono.text(),
                self.input_correo.text(),
                self.input_ocupacion.text()
            )

            QMessageBox.information(self, "Éxito", "Cliente actualizado correctamente.")
            self.limpiar_campos()
            self.cargar_tabla_clientes()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def eliminar_cliente_ui(self):
        try:
            if self.cliente_id_seleccionado is None:
                raise ValueError("Seleccione un cliente de la tabla para eliminar.")

            respuesta = QMessageBox.question(
                self,
                "Confirmar eliminación",
                "¿Está seguro de eliminar este cliente?"
            )

            if respuesta == QMessageBox.Yes:
                self.eliminar_cliente.ejecutar(self.cliente_id_seleccionado)
                QMessageBox.information(self, "Éxito", "Cliente eliminado correctamente.")
                self.limpiar_campos()
                self.cargar_tabla_clientes()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def limpiar_campos(self):
        self.cliente_id_seleccionado = None
        self.input_nombre.clear()
        self.input_telefono.clear()
        self.input_correo.clear()
        self.input_ocupacion.clear()
        self.tabla_clientes.clearSelection()