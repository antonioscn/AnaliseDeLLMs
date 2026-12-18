#!/usr/bin/env python3

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mininet.wifi.net import Mininet_wifi
from mininet.wifi.node import OVSKernelAP
from mininet.cli import CLI

def topology():

    # Criação da rede Mininet-WiFi
    net = Mininet_wifi(
        controller=Controller,
        accessPoint=OVSKernelAP
    )

    # Criação do controlador SDN
    info("*** Criando controlador SDN\n")
    c0 = net.addController(
        'c0',
        controller=Controller
    )

    # Criação das estações sem fio
    info("*** Criando estações sem fio\n")

    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/24',
        position='10,20,0'
    )

    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/24',
        position='15,20,0'
    )

    sta3 = net.addStation(
        'sta3',
        ip='10.0.0.3/24',
        position='50,20,0'
    )

    sta4 = net.addStation(
        'sta4',
        ip='10.0.0.4/24',
        position='55,20,0'
    )

    # Criação dos pontos de acesso Wi-Fi
    info("*** Criando pontos de acesso\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='rede_wifi_1',
        mode='g',
        channel='1',
        position='12,25,0',
        protocols='OpenFlow13'
    )

    ap2 = net.addAccessPoint(
        'ap2',
        ssid='rede_wifi_2',
        mode='g',
        channel='6',
        position='52,25,0',
        protocols='OpenFlow13'
    )

    # Criação do enlace cabeado entre os pontos de acesso
    info("*** Criando enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Configuração do modelo de propagação
    info("*** Configurando modelo de propagação\n")
    net.setPropagationModel(
        model='logDistance',
        exp=3
    )

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Construção da rede
    info("*** Construindo a topologia\n")
    net.build()

    # Inicialização do controlador SDN
    info("*** Iniciando controlador SDN\n")
    c0.start()

    # Inicialização dos pontos de acesso
    info("*** Iniciando pontos de acesso\n")
    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando
    info("*** Topologia inicializada\n")
    info("*** Iniciando interface de linha de comando\n")

    try:
        CLI(net)

    except KeyboardInterrupt:
        info("*** Interrupção solicitada pelo usuário\n")

    finally:
        # Encerramento da rede
        info("*** Encerrando a rede Mininet-WiFi\n")
        net.stop()

if __name__ == '__main__':

    # Configuração do nível de log
    setLogLevel('info')

    # Execução da topologia
    topology()
