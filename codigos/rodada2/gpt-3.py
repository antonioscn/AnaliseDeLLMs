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

    # Adição do controlador SDN
    info("*** Adicionando controlador SDN\n")
    c0 = net.addController(
        'c0',
        controller=Controller
    )

    # Adição das quatro estações sem fio
    info("*** Adicionando estações sem fio\n")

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
        position='40,20,0'
    )

    sta4 = net.addStation(
        'sta4',
        ip='10.0.0.4/24',
        position='45,20,0'
    )

    # Adição dos dois pontos de acesso Wi-Fi
    info("*** Adicionando pontos de acesso\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='RedeWiFi1',
        mode='g',
        channel='1',
        position='12,20,0'
    )

    ap2 = net.addAccessPoint(
        'ap2',
        ssid='RedeWiFi2',
        mode='g',
        channel='6',
        position='42,20,0'
    )

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Interligação cabeada entre os pontos de acesso
    info("*** Criando enlace Ethernet entre os APs\n")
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

    # Abertura da interface de linha de comando
    info("*** Iniciando CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


# Execução principal
if __name__ == '__main__':

    setLogLevel('info')

    try:
        topology()

    except KeyboardInterrupt:
        info("\n*** Simulação interrompida pelo usuário\n")
