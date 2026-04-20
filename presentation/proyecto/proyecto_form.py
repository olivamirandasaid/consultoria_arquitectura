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
    QFrame,
    QComboBox,
    QDateEdit
)
from PySide6.QtCore import QDate

from application.proyecto.registrar_proyecto import RegistrarProyecto
from application.proyecto.listar_proyectos import ListarProyectos
from application.proyecto.actualizar_proyecto import ActualizarProyecto
from application.proyecto.eliminar_proyecto import EliminarProyecto

from application.cliente.listar_clientes import ListarClientes
from application.tipo_proyecto.listar_tipos_proyectos import ListarTiposProyecto

from infrastructure.repositorios.proyecto_repositorio import ProyectoRepository
from infrastructure.repositorios.cliente_repositorio import ClienteRepository
from infrastructure.repositorios.tipo_proyecto_repositorio import TipoProyectoRepository


class ProyectoForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestión de Proyectos")
        self.setGeometry(200, 200, 1200, 700)

        self.proyecto_repo = ProyectoRepository()
        self.cliente_repo = ClienteRepository()
        self.tipo_repo = TipoProyectoRepository()

        self.registrar_proyecto = RegistrarProyecto(self.proyecto_repo)
        self.listar_proyectos = ListarProyectos(self.proyecto_repo)
        self.actualizar_proyecto = ActualizarProyecto(self.proyecto_repo)
        self.eliminar_proyecto = EliminarProyecto(self.proyecto_repo)

        self.listar_clientes = ListarClientes(self.cliente_repo)
        self.listar_tipos = ListarTiposProyecto(self.tipo_repo)

        self.proyecto_id_seleccionado = None

        # Campos
        self.label_nombre = QLabel("Nombre del proyecto:")
        self.input_nombre = QLineEdit()

        self.label_fecha_inicio = QLabel("Fecha inicio:")
        self.input_fecha_inicio = QDateEdit()
        self.input_fecha_inicio.setCalendarPopup(True)
        self.input_fecha_inicio.setDate(QDate.currentDate())

        self.label_fecha_fin = QLabel("Fecha fin:")
        self.input_fecha_fin = QDateEdit()
        self.input_fecha_fin.setCalendarPopup(True)
        self.input_fecha_fin.setDate(QDate.currentDate())

        self.label_estado = QLabel("Estado:")
        self.combo_estado = QComboBox()
        self.combo_estado.addItems(["Activo", "Pendiente", "Finalizado"])

        self.label_cliente = QLabel("Cliente:")
        self.combo_cliente = QComboBox()

        self.label_tipo = QLabel("Tipo de proyecto:")
        self.combo_tipo = QComboBox()

        # Botones
        self.boton_guardar = QPushButton("Guardar")
        self.boton_actualizar = QPushButton("Actualizar")
        self.boton_eliminar = QPushButton("Eliminar")
        self.boton_limpiar = QPushButton("Limpiar")

        self.boton_guardar.clicked.connect(self.guardar_proyecto)
        self.boton_actualizar.clicked.connect(self.actualizar_proyecto_ui)
        self.boton_eliminar.clicked.connect(self.eliminar_proyecto_ui)
        self.boton_limpiar.clicked.connect(self.limpiar_campos)

        # Tabla
        self.tabla_proyectos = QTableWidget()
        self.tabla_proyectos.setColumnCount(7)
        self.tabla_proyectos.setHorizontalHeaderLabels([
            "ID", "Nombre", "Fecha Inicio", "Fecha Fin",
            "Estado", "Cliente", "Tipo"
        ])
        self.tabla_proyectos.cellClicked.connect(self.cargar_desde_tabla)

        # Layout principal
        layout_principal = QVBoxLayout()

        header = QLabel("Gestión de Proyectos")
        header.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 10px;")

        # Tarjeta formulario
        form_card = QFrame()
        form_layout = QVBoxLayout()

        fila_1 = QHBoxLayout()
        col_1 = QVBoxLayout()
        col_1.addWidget(self.label_nombre)
        col_1.addWidget(self.input_nombre)

        col_2 = QVBoxLayout()
        col_2.addWidget(self.label_estado)
        col_2.addWidget(self.combo_estado)

        fila_1.addLayout(col_1)
        fila_1.addLayout(col_2)

        fila_2 = QHBoxLayout()
        col_3 = QVBoxLayout()
        col_3.addWidget(self.label_fecha_inicio)
        col_3.addWidget(self.input_fecha_inicio)

        col_4 = QVBoxLayout()
        col_4.addWidget(self.label_fecha_fin)
        col_4.addWidget(self.input_fecha_fin)

        fila_2.addLayout(col_3)
        fila_2.addLayout(col_4)

        fila_3 = QHBoxLayout()
        col_5 = QVBoxLayout()
        col_5.addWidget(self.label_cliente)
        col_5.addWidget(self.combo_cliente)

        col_6 = QVBoxLayout()
        col_6.addWidget(self.label_tipo)
        col_6.addWidget(self.combo_tipo)

        fila_3.addLayout(col_5)
        fila_3.addLayout(col_6)

        layout_botones = QHBoxLayout()
        layout_botones.addWidget(self.boton_guardar)
        layout_botones.addWidget(self.boton_actualizar)
        layout_botones.addWidget(self.boton_eliminar)
        layout_botones.addWidget(self.boton_limpiar)

        form_layout.addLayout(fila_1)
        form_layout.addLayout(fila_2)
        form_layout.addLayout(fila_3)
        form_layout.addLayout(layout_botones)
        form_card.setLayout(form_layout)

        # Tarjeta tabla
        table_card = QFrame()
        table_layout = QVBoxLayout()

        table_title = QLabel("Lista de Proyectos")
        table_title.setStyleSheet("font-size: 16px; font-weight: bold;")

        table_layout.addWidget(table_title)
        table_layout.addWidget(self.tabla_proyectos)
        table_card.setLayout(table_layout)

        layout_principal.addWidget(header)
        layout_principal.addWidget(form_card)
        layout_principal.addWidget(table_card)

        self.setLayout(layout_principal)

        # Estilos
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

            QLineEdit, QComboBox, QDateEdit {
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

        self.cargar_combos()
        self.cargar_tabla()

    def cargar_combos(self):
        self.combo_cliente.clear()
        self.combo_tipo.clear()

        self.combo_cliente.addItem("Seleccione un cliente", None)
        self.combo_tipo.addItem("Seleccione un tipo", None)

        clientes = self.listar_clientes.ejecutar()
        tipos = self.listar_tipos.ejecutar()

        for cliente in clientes:
            self.combo_cliente.addItem(cliente.nombre, cliente.id)

        for tipo in tipos:
            self.combo_tipo.addItem(tipo.nombre, tipo.id)

    def guardar_proyecto(self):
        try:
            cliente_id = self.combo_cliente.currentData()
            tipo_id = self.combo_tipo.currentData()

            proyecto = self.registrar_proyecto.ejecutar(
                self.input_nombre.text(),
                self.input_fecha_inicio.date().toPython(),
                self.input_fecha_fin.date().toPython(),
                self.combo_estado.currentText(),
                cliente_id,
                tipo_id
            )

            QMessageBox.information(
                self,
                "Éxito",
                f"Proyecto guardado correctamente: {proyecto.nombre}"
            )

            self.limpiar_campos()
            self.cargar_tabla()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def cargar_tabla(self):
        proyectos = self.listar_proyectos.ejecutar()
        clientes = self.listar_clientes.ejecutar()
        tipos = self.listar_tipos.ejecutar()

        mapa_clientes = {cliente.id: cliente.nombre for cliente in clientes}
        mapa_tipos = {tipo.id: tipo.nombre for tipo in tipos}

        self.tabla_proyectos.setRowCount(len(proyectos))

        for fila, proyecto in enumerate(proyectos):
            self.tabla_proyectos.setItem(fila, 0, QTableWidgetItem(str(proyecto.id)))
            self.tabla_proyectos.setItem(fila, 1, QTableWidgetItem(proyecto.nombre))
            self.tabla_proyectos.setItem(fila, 2, QTableWidgetItem(str(proyecto.fecha_inicio)))
            self.tabla_proyectos.setItem(fila, 3, QTableWidgetItem(str(proyecto.fecha_fin)))
            self.tabla_proyectos.setItem(fila, 4, QTableWidgetItem(proyecto.estado))
            self.tabla_proyectos.setItem(
                fila, 5, QTableWidgetItem(mapa_clientes.get(proyecto.cliente_id, "N/D"))
            )
            self.tabla_proyectos.setItem(
                fila, 6, QTableWidgetItem(mapa_tipos.get(proyecto.tipo_proyecto_id, "N/D"))
            )

        self.tabla_proyectos.resizeColumnsToContents()

    def cargar_desde_tabla(self, fila, columna):
        self.proyecto_id_seleccionado = int(self.tabla_proyectos.item(fila, 0).text())

        nombre = self.tabla_proyectos.item(fila, 1).text()
        fecha_inicio = self.tabla_proyectos.item(fila, 2).text()
        fecha_fin = self.tabla_proyectos.item(fila, 3).text()
        estado = self.tabla_proyectos.item(fila, 4).text()
        cliente_nombre = self.tabla_proyectos.item(fila, 5).text()
        tipo_nombre = self.tabla_proyectos.item(fila, 6).text()

        self.input_nombre.setText(nombre)
        self.input_fecha_inicio.setDate(QDate.fromString(fecha_inicio, "yyyy-MM-dd"))
        self.input_fecha_fin.setDate(QDate.fromString(fecha_fin, "yyyy-MM-dd"))

        index_estado = self.combo_estado.findText(estado)
        if index_estado >= 0:
            self.combo_estado.setCurrentIndex(index_estado)

        index_cliente = self.combo_cliente.findText(cliente_nombre)
        if index_cliente >= 0:
            self.combo_cliente.setCurrentIndex(index_cliente)

        index_tipo = self.combo_tipo.findText(tipo_nombre)
        if index_tipo >= 0:
            self.combo_tipo.setCurrentIndex(index_tipo)

    def actualizar_proyecto_ui(self):
        try:
            if self.proyecto_id_seleccionado is None:
                raise ValueError("Seleccione un proyecto de la tabla para actualizar.")

            cliente_id = self.combo_cliente.currentData()
            tipo_id = self.combo_tipo.currentData()

            self.actualizar_proyecto.ejecutar(
                self.proyecto_id_seleccionado,
                self.input_nombre.text(),
                self.input_fecha_inicio.date().toPython(),
                self.input_fecha_fin.date().toPython(),
                self.combo_estado.currentText(),
                cliente_id,
                tipo_id
            )

            QMessageBox.information(self, "Éxito", "Proyecto actualizado correctamente.")
            self.limpiar_campos()
            self.cargar_tabla()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def eliminar_proyecto_ui(self):
        try:
            if self.proyecto_id_seleccionado is None:
                raise ValueError("Seleccione un proyecto de la tabla para eliminar.")

            respuesta = QMessageBox.question(
                self,
                "Confirmar eliminación",
                "¿Está seguro de eliminar este proyecto?"
            )

            if respuesta == QMessageBox.Yes:
                self.eliminar_proyecto.ejecutar(self.proyecto_id_seleccionado)
                QMessageBox.information(self, "Éxito", "Proyecto eliminado correctamente.")
                self.limpiar_campos()
                self.cargar_tabla()

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def limpiar_campos(self):
        self.proyecto_id_seleccionado = None
        self.input_nombre.clear()
        self.input_fecha_inicio.setDate(QDate.currentDate())
        self.input_fecha_fin.setDate(QDate.currentDate())
        self.combo_estado.setCurrentIndex(0)
        self.combo_cliente.setCurrentIndex(0)
        self.combo_tipo.setCurrentIndex(0)
        self.tabla_proyectos.clearSelection()