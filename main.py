#Programa desenvolvido por Jeovani Capeio
#Email: dorivaldocajamba@gmail.com
#GitHub: https://github.com/jeovani-capeio

import sys
from PyQt6.QtWidgets import (
                    QFrame,QApplication,QLabel,QWidget,QSpinBox,
                    QDoubleSpinBox,QPushButton,QHBoxLayout,QVBoxLayout,
                    QGroupBox,QSizePolicy,QListWidgetItem,QListWidget
                    )           
from PyQt6.QtCore import Qt
from datetime import datetime


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Caixa de Registo')
        # self.resize(500,500)
        self.setStyleSheet('background:white')
        self.setMinimumSize(0,700)
        

        #Cores
        self.cor_background_widget = '#F3F7FD'   # painéis: branco com um toque de azul
        self.cor_border_widget = '#D3DEF0'       # contornos dos painéis
        self.cor_normal = '#AFC1DF'              # contorno dos campos numéricos
        self.cor_btn = '#1D4ED8'                 # azul principal (botão Calcular)
        self.cor_texto = '#0B1220'               # preto azulado (texto principal)
        self.cor_texto_sec = '#5A6B85'           # cinza azulado (texto secundário)
        
        #Layout principal
        self.layout_principal = QHBoxLayout(self)

        #Caixas de principais
        self.frame_left()
        self.frame_right()

        

        

    def frame_left(self):
        '''Caixa onde vai conter o codigo principal'''
        self.layout_box_left = QVBoxLayout()
        self.box_left = QWidget()
        


        #Titulo titulo
        self.titulo = QLabel('Caixa de Registo')
        self.titulo.setStyleSheet(f'color:{self.cor_texto};font-size:25px;font-weight:bold')

        #Subtitulo
        self.subtitulo = QLabel('Controle as suas vendas diárias')
        self.subtitulo.setStyleSheet(f'color:{self.cor_texto_sec}')

        self.inputs()
        self.resultado()

        #layout box_left
        self.box_left.setLayout(self.layout_box_left)
        self.layout_box_left.addWidget(self.titulo)
        self.layout_box_left.addWidget(self.subtitulo)
        self.layout_box_left.addWidget(self.ctn_inputs,stretch=2)
        self.layout_box_left.addWidget(self.ctn_resul,stretch=1)

        #Layout janela
        self.layout_principal.addWidget(self.box_left)


    def inputs(self):
        
        self.ctn_inputs = QWidget()
        self.ctn_inputs.setStyleSheet(f'''border:1px solid {self.cor_border_widget};
                                color:{self.cor_texto};
                                background:{self.cor_background_widget};
                                border-radius:8px;
                                font-weight:bold;
                                font-size:15px;
                                ''')

        #Inicio Frame de Spins----------------------------------
        self.frame_spins_PQ = QFrame()
        self.frame_spins_PQ.setStyleSheet(f'border:none;')
        self.frame_spins_PQ.setMaximumHeight(100)   
        # ----------Layout frame_spins_PQ
        self.ctn_frame_spins_PQ = QHBoxLayout(self.frame_spins_PQ)


        self.price_box = QGroupBox('Preço Unitário')
        self.price_box.setStyleSheet('''
                            #preco::up-button{
                                width:25px;
                                border:none;
                                border-radius:3px;
                                background-color:#DCE7F8;
                               
                                }
                            
                            #preco::down-button{
                                width:25px;
                                border:none;
                                border-radius:3px;
                                background-color:#DCE7F8;
                                border-bottom-right-radius:5px}
                                
                            #preco::up-button:hover,#preco::down-button:hover{
                                background-color:#C3D6F3;
                            }
                            ''')
        self.price_layout=QVBoxLayout(self.price_box)
        
        self.unitary_price = QSpinBox()
        self.unitary_price.setObjectName('preco')
        self.unitary_price.setMinimum(0)
        self.unitary_price.setMaximum(100000000)
        self.price_layout.addWidget(self.unitary_price,alignment=Qt.AlignmentFlag.AlignBottom)
        self.unitary_price.setStyleSheet(f'''background:#FFFFFF;height:35px;border:1px solid {self.cor_normal};
                                border-radius:5px;
                                ''')
        #==============================
        self.quantity_box = QGroupBox('Quantidade')
        self.quantity_box.setStyleSheet('''
                            #qt::up-button{
                                width:25px;
                                border:none;
                                border-radius:3px;
                                background-color:#DCE7F8;
                                
                                }
                            
                            #qt::down-button{
                                width:25px;
                                border:none;
                                border-radius:3px;
                                background-color:#DCE7F8;
                                border-bottom-right-radius:5px}
                                
                            #qt::up-button:hover,#qt::down-button:hover{
                                background-color:#C3D6F3;
                            }
                            ''')
        self.quantitate_layout = QVBoxLayout(self.quantity_box)

        self.quantity = QSpinBox(self.quantity_box)
        self.quantity.setObjectName('qt')
        self.quantity.setMinimum(0)
        self.quantity.setMaximum(100000000)
        self.quantitate_layout.addWidget(self.quantity,alignment=Qt.AlignmentFlag.AlignBottom)
        self.quantity.setStyleSheet(f'''background:#FFFFFF;height:35px;border:1px solid {self.cor_normal};
                                    border-radius:5px''')

        self.ctn_frame_spins_PQ.addWidget(self.price_box)
        self.ctn_frame_spins_PQ.addWidget(self.quantity_box)

        #Fim Frame de Spins------------------------------------

        #Inicio Frame Valor Pago----------------------------------
        self.frame_cliente_values_box = QGroupBox('Valor pago pelo cliente(Kz)')
        self.frame_cliente_values_box.setMaximumHeight(100)
        self.frame_cliente_values_box.setStyleSheet('''
                            *{border:none}
                             #cliente::up-button{
                                 width:25px;
                                 border:none;
                                 border-radius:3px;
                                 background-color:#DCE7F8;
                                 }
                            
                            #cliente::down-button{
                                width:25px;
                                border:none;
                                border-radius:3px;
                                background-color:#DCE7F8;
                                border-bottom-right-radius:5px}
                                
                            #cliente::up-button:hover,#cliente::down-button:hover{
                                background-color:#C3D6F3;
                            }
                            ''')
        self.frame_cliente_layout = QVBoxLayout(self.frame_cliente_values_box)
        

        self.values_cliente = QSpinBox()
        self.values_cliente.setObjectName('cliente')
        self.values_cliente.setMinimum(0)
        self.values_cliente.setMaximum(100000000)
        self.frame_cliente_layout.addWidget(self.values_cliente,alignment=Qt.AlignmentFlag.AlignBottom)
        self.values_cliente.setStyleSheet(f'''
                                    background:#FFFFFF;height:45%;border:1px solid {self.cor_normal};
                                    border-radius''')
        

        #Fim Frame Valor pago------------------------------------

        #Inicio Botão --------------------------------
        self.btn = QPushButton('Calcular')
        self.btn.setMaximumHeight(50)
        self.btn.setStyleSheet(f'''
                            background:{self.cor_btn};
                            color:white;
                            font-weight:bold;
                            font-size:18px''')
        self.btn.clicked.connect(self.calcular_produto)

        self.btn_zerar = QPushButton('Limpar')
        self.btn_zerar.setSizePolicy(QSizePolicy.Policy.Fixed,QSizePolicy.Policy.Fixed)
        self.btn_zerar.setStyleSheet('''
                            background:#FFFFFF;
                            color:#1D4ED8;
                            border:1px solid #1D4ED8;
                            width:80px;
                            height:40px''')
        self.btn_zerar.clicked.connect(self.clear)



        
        #Layout inputs
        self.layout_inputs = QVBoxLayout(self.ctn_inputs)
        self.layout_inputs.addWidget(self.frame_spins_PQ)
        self.layout_inputs.addWidget(self.frame_cliente_values_box)
        self.layout_inputs.addWidget(self.btn)
        self.layout_inputs.addWidget(self.btn_zerar)

        return self.ctn_inputs

    

    def resultado(self):
        self.ctn_resul = QWidget()
        self.ctn_resul.setStyleSheet(f'''border:1px solid {self.cor_border_widget};
                    color:{self.cor_texto};
                    border-radius:8px;
                    background:{self.cor_background_widget};''')

        #Label resulatdo
        self.text_resultado = QLabel('Resultado')
        self.text_resultado.setStyleSheet('''
                                font-size:20px;
                                font-weight:bold;
                                border:none;''')

        #Total box----------------------- 
        self.total_ctn = QFrame()
        self.layout_total_ctn = QHBoxLayout(self.total_ctn)
        self.total_ctn.setStyleSheet(f'''
                            border:none''')
        
        self.total_label = QLabel('Total de Compra:')
        self.total_label.setStyleSheet('''
                         
                            font-weight:bold;
                            font-size:15px ''')

        self.total_valor = QLabel('0 Kz')
        self.total_valor.setStyleSheet('''
                            background:#E3ECFA;
                            color:#0B1220;
                            border-radius:2px;
                            padding-left:5px;
                            height:10px;
                            font-weight:bold;
                            font-size:15px ''')


        self.layout_total_ctn.addWidget(self.total_label)
        self.layout_total_ctn.addWidget(self.total_valor)


        #Troco box-----------------
        self.troco_ctn = QFrame()
        self.layout_troco_ctn = QHBoxLayout(self.troco_ctn)
        self.troco_ctn.setStyleSheet(f'''
                                    border:none''')

        self.troco_label = QLabel('Troco:')
        self.troco_label.setStyleSheet('''
                                 
                                    font-weight:bold;
                                    font-size:15px '''
                                       )


        self.troco_valor = QLabel('0 Kz')
        self.troco_valor.setStyleSheet('''
                            background:#E3ECFA;
                            color:#0B1220;
                            border-radius:2px;
                            padding-left:5px;
                            height:10px;
                            font-weight:bold;
                            font-size:15px ''')
        

        self.layout_troco_ctn.addWidget(self.troco_label)
        self.layout_troco_ctn.addWidget(self.troco_valor)


        #Layout Resultado
        self.layout_resultado = QVBoxLayout(self.ctn_resul)
        self.layout_resultado.addWidget(self.text_resultado)
        self.layout_resultado.addWidget(self.total_ctn)
        self.layout_resultado.addWidget(self.troco_ctn)

        return self.ctn_resul
        

    ##############Logica do programa ##############################

    def calcular_produto(self):
        preco = self.unitary_price.value()
        qtd = self.quantity.value()
        valor_cliente = self.values_cliente.value()

        pagar = preco*qtd
        self.total_valor.setText(f'{pagar} Kz')
        
        if valor_cliente < pagar or pagar == 0 :
            self.troco_valor.setText('0 Kz')
        else:
            troco =  valor_cliente - pagar
            self.troco_valor.setText(f'{troco} Kz')
            self.add_historico(
                qt = qtd,
                troco = troco,
                valor_cliente = valor_cliente,
                compra = pagar,
                pu = preco
            )

    def clear(self):
        self.unitary_price.setValue(0)
        self.quantity.setValue(0)
        self.values_cliente.setValue(0)
        self.troco_valor.setText('0 Kz')
        self.total_valor.setText('0 Kz')
    

    def frame_right(self):
        '''Caixa onde vai conter o Historico e o Balanço'''
        self.box_right = QWidget()
        self.layout_box_right = QVBoxLayout(self.box_right)
        self.box_right.setSizePolicy(QSizePolicy.Policy.Ignored,QSizePolicy.Policy.Preferred)


        #Titulo
        self.titulo_historico = QLabel('Histórico')
        self.titulo_historico.setStyleSheet('''
                        font-size:24px;
                        color:#0B1220;
                        font-weight:bold''')

        #Lista de historico
        self.listar_history = QListWidget()
        self.listar_history.setStyleSheet('''
                    QListWidget{
                        border-radius:5px;
                        border:none;
                    }

                    QScrollBar:vertical{
                        background:transparent;
                        width:10px;
                        margin:2px;
                    }
                    QScrollBar::handle:vertical{
                        background:#C3D6F3;
                        min-height:30px;
                        border-radius:3px;
                    }
                    QScrollBar::handle:vertical:hover{
                        background:#9DB8E8;
                    }
                    QScrollBar::handle:vertical:pressed{
                        background:#1D4ED8;
                    }

                    QScrollBar:horizontal{
                        background:transparent;
                        height:10px;
                        margin:2px;
                    }
                    QScrollBar::handle:horizontal{
                        background:#C3D6F3;
                        min-width:30px;
                        border-radius:3px;
                    }
                    QScrollBar::handle:horizontal:hover{
                        background:#9DB8E8;
                    }
                    QScrollBar::handle:horizontal:pressed{
                        background:#1D4ED8;
                    }

                    QScrollBar::add-line, QScrollBar::sub-line{
                        width:0px;
                        height:0px;
                        background:none;
                        border:none;
                    }
                    QScrollBar::add-page, QScrollBar::sub-page{
                        background:transparent;
                    }
                    ''')

        
        self.layout_box_right.addWidget(self.titulo_historico,alignment=Qt.AlignmentFlag.AlignHCenter)
        self.layout_box_right.addWidget(self.listar_history)
        self.layout_principal.addWidget(self.box_right)


    def add_historico(self,qt,troco,valor_cliente,compra,pu):
        dici = {
            'Preço Unitario':pu,
            'Quantidade':qt,
            'Compra':compra,
            'Cliente':valor_cliente,
            'Troco':troco
        }
        data_actual = datetime.now()
        hora = data_actual.strftime('%H:%M:%S')
        data = data_actual.strftime('%d/%m/%Y')
        
        info = QGroupBox(f'{hora} | {data}')
        info.setStyleSheet('''
                    border:1px solid #C9D6EE;
                    padding:5px;
                    color:#0B1220;
                    margin-bottom:8px;
                    
                    ''')
        layout_info = QVBoxLayout(info)

        for key, value in dici.items():
            if key != 'Quantidade' :
                label = QLabel(f'{key}: {value} Kz')
                label.setStyleSheet('''
                                        margin:0px;
                                        color:#0B1220;
                                        border:none''')
            else:
                label = QLabel(f'{key}: {value}')
                label.setStyleSheet('''
                        margin:0px;
                        color:#0B1220;
                        border:none''')
            layout_info.addWidget(label)

        item = QListWidgetItem()
        
        self.listar_history.addItem(item)
        self.listar_history.setItemWidget(item,info)
        item.setSizeHint(info.sizeHint())
        return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    janela = App()
    janela.show()

    sys.exit(app.exec())
