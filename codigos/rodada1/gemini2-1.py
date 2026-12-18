#!/usr/bin/env python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria e executa uma topologia Wi-Fi básica com duas estações, um AP e um controlador."""

    # Inicializa a instância do Mininet-WiFi com controlador padrão
    net = Mininet_wifi(controller=Controller)

    info("*** Criando os nós da rede\n")
    # Adiciona o controlador SDN
    c0 = net.addController('c0')

    # Adiciona o ponto de acesso sem fio com SSID, modo e canal definidos
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='rede-wifi-simples',
        mode='g',
        channel='1',
        position='15,30,0',
        range=50
    )

    # Adiciona as duas estações sem fio dentro da área de cobertura do AP
    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/8',
        mac='00:00:00:00:00:01',
        position='10,20,0'
    )
    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/8',
        mac='00:00:00:00:00:02',
        position='20,20,0'
    )

    info("*** Configurando o modelo de propagação sem fio\n")
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Configurando as interfaces e nós da rede\n")
    net.configureNodes()

    info("*** Construindo e iniciando a topologia\n")
    net.build()
    c0.start()
    ap1.start([c0])

    info("*** Verificando conectividade inicial (pingAll)\n")
    net.pingAll()

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
