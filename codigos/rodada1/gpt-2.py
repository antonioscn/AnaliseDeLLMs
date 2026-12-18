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
        position='20,20,0'
    )

    # Criação do ponto de acesso sem fio
    info("*** Criando ponto de acesso\n")
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='rede_wifi',
        mode='g',
        channel='1',
        position='15,20,0',
        protocols='OpenFlow13'
    )

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Construção da topologia
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador
    info("*** Iniciando controlador SDN\n")
    c0.start()

    # Inicialização do ponto de acesso associado ao controlador
    info("*** Iniciando ponto de acesso\n")
    ap1.start([c0])

    # Abertura da interface de linha de comando
    info("*** Iniciando interface de linha de comando\n")

    try:
        CLI(net)
    except KeyboardInterrupt:
        info("*** Interrupção solicitada\n")
    finally:
        # Encerramento da rede
        info("*** Encerrando a rede\n")
        net.stop()

if __name__ == '__main__':

    # Configuração do nível de log
    setLogLevel('info')

    # Execução da topologia
    topology()
