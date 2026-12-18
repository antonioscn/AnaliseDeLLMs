#!/usr/bin/env python3

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mininet.wifi.net import Mininet_wifi
from mininet.wifi.node import OVSKernelAP

def topology():

    # Criação da rede Wi-Fi com controlador SDN
    net = Mininet_wifi(
        controller=Controller,
        accessPoint=OVSKernelAP
    )

    info("*** Criando controlador SDN\n")
    c0 = net.addController(
        'c0',
        controller=Controller,
        ip='127.0.0.1',
        port=6653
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

    # Criação do ponto de acesso
    info("*** Criando ponto de acesso\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='rede_wifi',
        mode='g',
        channel='1',
        position='15,20,0',
        encrypt='wpa2',
        passwd='12345678',
        protocols='OpenFlow13'
    )

    # Configuração dos parâmetros de propagação e posicionamento
    info("*** Configurando propagação e nós\n")

    net.setPropagationModel(
        model="logDistance",
        exp=3
    )

    net.configureNodes()

    # Construção e inicialização da rede
    info("*** Construindo a rede\n")

    net.build()

    info("*** Iniciando controlador\n")
    c0.start()

    info("*** Iniciando ponto de acesso\n")
    ap1.start([c0])

    # Inicialização da comunicação sem fio
    info("*** Iniciando CLI\n")
    info("*** A rede está pronta para testes\n")

    try:
        net.interact()
    except KeyboardInterrupt:
        info("*** Interrupção solicitada pelo usuário\n")
    finally:
        info("*** Encerrando a rede\n")
        net.stop()

if __name__ == '__main__':

    setLogLevel('info')

    topology()
