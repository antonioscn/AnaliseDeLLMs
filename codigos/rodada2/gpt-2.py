#!/usr/bin/env python3

# Importações necessárias
from mininet.net import Mininet
from mininet.node import Controller
from mininet.log import setLogLevel, info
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
        position='20,20,0'
    )

    # Criação do ponto de acesso
    info("*** Adicionando ponto de acesso\n")
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='RedeWiFi',
        mode='g',
        channel='1',
        position='15,20,0'
    )

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador
    info("*** Iniciando controlador SDN\n")
    c0.start()

    # Inicialização do ponto de acesso
    info("*** Iniciando ponto de acesso\n")
    ap1.start([c0])

    # Abertura da interface de linha de comando
    info("*** Iniciando CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando rede\n")
    net.stop()


# Função principal
if __name__ == '__main__':
    setLogLevel('info')

    try:
        topology()
    except KeyboardInterrupt:
        info("\n*** Simulação interrompida\n")
