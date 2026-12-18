#!/usr/bin/env python3

# Importações necessárias
from mininet.log import setLogLevel, info
from mininet.node import Controller
from mininet.wifi.net import Mininet_wifi
from mininet.cli import CLI


def topology():

    # Criação da rede Mininet-WiFi
    net = Mininet_wifi(
        controller=Controller
    )

    # Criação do controlador SDN padrão
    info("*** Adicionando controlador SDN\n")
    c0 = net.addController(
        'c0',
        controller=Controller
    )

    # Criação das estações sem fio
    info("*** Adicionando estações sem fio\n")

    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/24',
        position='10,20,0'
    )

    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/24',
        position='15,25,0'
    )

    sta3 = net.addStation(
        'sta3',
        ip='10.0.0.3/24',
        position='50,20,0'
    )

    sta4 = net.addStation(
        'sta4',
        ip='10.0.0.4/24',
        position='55,25,0'
    )

    # Criação dos pontos de acesso Wi-Fi
    info("*** Adicionando pontos de acesso\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='RedeWiFi1',
        mode='g',
        channel='1',
        position='12,22,0',
        range=30
    )

    ap2 = net.addAccessPoint(
        'ap2',
        ssid='RedeWiFi2',
        mode='g',
        channel='6',
        position='52,22,0',
        range=30
    )

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Criação do enlace cabeado entre os pontos de acesso
    info("*** Interligando os pontos de acesso por Ethernet\n")
    net.addLink(
        ap1,
        ap2
    )

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador SDN
    info("*** Iniciando controlador SDN\n")
    c0.start()

    # Inicialização dos pontos de acesso
    info("*** Iniciando pontos de acesso\n")
    ap1.start([c0])
    ap2.start([c0])

    # Verificação da topologia
    info("*** Topologia configurada\n")
    info("*** AP1: sta1 e sta2 | Canal 1\n")
    info("*** AP2: sta3 e sta4 | Canal 6\n")
    info("*** Enlace cabeado: ap1 <--> ap2\n")

    # Abertura da interface de linha de comando
    info("*** Iniciando CLI do Mininet-WiFi\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


# Função principal
if __name__ == '__main__':

    setLogLevel('info')

    try:
        topology()

    except KeyboardInterrupt:
        info("\n*** Simulação interrompida pelo usuário\n")
