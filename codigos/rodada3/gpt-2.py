#!/usr/bin/env python3

# Importação das bibliotecas necessárias
from mininet.log import setLogLevel, info
from mininet.node import Controller
from mininet.wifi.net import Mininet_wifi
from mininet.wifi.node import OVSKernelAP
from mininet.cli import CLI


def topology():

    # Criação da rede Mininet-WiFi
    net = Mininet_wifi(
        controller=Controller,
        accessPoint=OVSKernelAP
    )

    info('\n*** Criando controlador SDN\n')

    # Adição do controlador padrão
    c0 = net.addController(
        'c0',
        controller=Controller
    )

    info('\n*** Criando estações sem fio\n')

    # Adição da estação 1
    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/24',
        position='10,20,0'
    )

    # Adição da estação 2
    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/24',
        position='20,20,0'
    )

    info('\n*** Criando ponto de acesso\n')

    # Adição do ponto de acesso com canal 1
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='RedeWiFi',
        mode='g',
        channel='1',
        position='15,15,0',
        protocols='OpenFlow13'
    )

    info('\n*** Configurando os nós sem fio\n')

    # Configuração dos nós da rede
    net.configureNodes()

    info('\n*** Construindo a topologia\n')

    # Construção da rede
    net.build()

    info('\n*** Inicializando controlador SDN\n')

    # Inicialização do controlador
    c0.start()

    info('\n*** Inicializando ponto de acesso\n')

    # Inicialização do ponto de acesso associado ao controlador
    ap1.start([c0])

    info('\n*** Topologia iniciada com sucesso\n')

    # Abertura da interface de linha de comando
    CLI(net)

    info('\n*** Encerrando a rede\n')

    # Finalização da simulação
    net.stop()


if __name__ == '__main__':

    # Configuração do nível de mensagens
    setLogLevel('info')

    # Execução da topologia
    topology()
