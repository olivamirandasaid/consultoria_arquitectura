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

from application.tipo_proyecto.registrar_tipo_proyecto import RegistrarTipoProyecto
from application.tipo_proyecto.listar_tipos_proyectos import ListarTiposProyecto
from application.tipo_proyecto.actualizar_tipo_proyecto import ActualizarTipoProyecto
from application.tipo_proyecto.eliminar_tipo_proyecto import EliminarTipoProyecto
from infrastructure.repositorios.tipo_proyecto_repositorio import TipoProyectoRepository


class TipoProyectoForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestión de Tipos de Proyecto")
        self.setGeometry(200, 200, 1100, 650)

        self.repositorio = TipoProyectoRepository()
        self.registrar = RegistrarTipoProyecto(self.repositorio)
        self.listar = ListarTiposProyecto(self.repositorio)
        self.actualizar = ActualizarTipoProyecto(self.repositorio)
        self.eliminar = EliminarTipoProyecto(self.repositorio)

        self.tipo_id_seleccionado = None

        self.label_nombre = QLabel("Nombre del tipo:")
        self.input_nombre = QLineEdit()

        self.label_descripcion = QLabel("Descripción:")
        self.input_descripcion = QLineEdit()

        self.boton_guardar = QPushButton("Guardar")
        self.boton_actualizar = QPushButton("Actualizar")
        self.boton_eliminar = QPushButton("Eliminar")
        self.boton_limpiar = QPushButton("Limpiar")

        self.boton_guardar.clicked.connect(self.guardar_tipo)
        self.boton_actualizar.clicked.connect(self.actualizar_tipo)
        self.boton_eliminar.clicked.connect(self.eliminar_tipo)
        self.boton_limpiar.clicked.connect(self.limpiar_campos)

        self.tabla_tipo_proyecto = QTableWidget()
        self.tabla_tipo_proyecto.setColumnCount(3)
        self.tabla_tipo_proyecto.setHorizontalHeaderLabels(
            ["ID", "Nombre", "Descripción"]
        )
        self.tabla_tipo_proyecto.cellClicked.connect(self.cargar_desde_tabla)

        # Layout principal horizontal: sidebar + contenido
        layout_principal = QVBoxLayout()

        # Sidebar

    

        # Contenido derecho

        # Header
        header = QLabel("Gestión de Tipos de Proyecto")
        header.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 10px;")

        # Tarjeta formulario
        form_card = QFrame()
        form_layout = QVBoxLayout()

        form_layout.addWidget(self.label_nombre)
        form_layout.addWidget(self.input_nombre)

        form_layout.addWidget(self.label_descripcion)
        form_layout.addWidget(self.input_descripcion)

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

        table_title = QLabel("Lista de Tipos de Proyecto")
        table_title.setStyleSheet("font-size: 16px; font-weight: bold;")

        table_layout.addWidget(table_title)
        table_layout.addWidget(self.tabla_tipo_proyecto)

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

        self.cargar_tabla()

    def guardar_tipo(self):
        try:
            tipo = self.registrar.ejecutar(
                self.input_nombre.text(),
                self.input_descripcion.text()
            )

            QMessageBox.information(self, "Éxito", f"Tipo creado: {tipo.nombre}")
            self.limpiar_campos()
            self.cargar_tabla()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def cargar_tabla(self):
        tipos = self.listar.ejecutar()
        self.tabla_tipo_proyecto.setRowCount(len(tipos))

        for fila, tipo in enumerate(tipos):
            self.tabla_tipo_proyecto.setItem(fila, 0, QTableWidgetItem(str(tipo.id)))
            self.tabla_tipo_proyecto.setItem(fila, 1, QTableWidgetItem(tipo.nombre))
            self.tabla_tipo_proyecto.setItem(fila, 2, QTableWidgetItem(tipo.descripcion or ""))

        self.tabla_tipo_proyecto.resizeColumnsToContents()

    def cargar_desde_tabla(self, fila, columna):
        self.tipo_id_seleccionado = int(self.tabla_tipo_proyecto.item(fila, 0).text())
        self.input_nombre.setText(self.tabla_tipo_proyecto.item(fila, 1).text())
        self.input_descripcion.setText(self.tabla_tipo_proyecto.item(fila, 2).text())

    def actualizar_tipo(self):
        try:
            if self.tipo_id_seleccionado is None:
                raise ValueError("Selecciona un tipo de proyecto de la tabla.")

            self.actualizar.ejecutar(
                self.tipo_id_seleccionado,
                self.input_nombre.text(),
                self.input_descripcion.text()
            )

            QMessageBox.information(self, "Éxito", "Tipo de proyecto actualizado correctamente.")
            self.limpiar_campos()
            self.cargar_tabla()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def eliminar_tipo(self):
        try:
            if self.tipo_id_seleccionado is None:
                raise ValueError("Selecciona un tipo de proyecto de la tabla.")

            respuesta = QMessageBox.question(
                self,
                "Confirmar eliminación",
                "¿Está seguro de eliminar este tipo de proyecto?"
            )

            if respuesta == QMessageBox.Yes:
                self.eliminar.ejecutar(self.tipo_id_seleccionado)
                QMessageBox.information(self, "Éxito", "Tipo de proyecto eliminado correctamente.")
                self.limpiar_campos()
                self.cargar_tabla()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def limpiar_campos(self):
        self.tipo_id_seleccionado = None
        self.input_nombre.clear()
        self.input_descripcion.clear()
        self.tabla_tipo_proyecto.clearSelection()