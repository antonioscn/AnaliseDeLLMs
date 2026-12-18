#!/usr/bin/env python3

# Importação das bibliotecas do Mininet-WiFi
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mininet.wifi.net import Mininet_wifi
from mininet.wifi.node import OVSKernelAP
from mininet.cli import CLI


def topology():

    # Criação da rede utilizando Mininet-WiFi
    net = Mininet_wifi(
        controller=Controller,
        accessPoint=OVSKernelAP
    )

    info('\n*** Criando controlador SDN\n')

    # Adição do controlador
    c0 = net.addController(
        'c0',
        controller=Controller,
        ip='127.0.0.1',
        port=6653
    )

    info('\n*** Criando estações sem fio\n')

    # Estação sem fio 1
    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/24',
        position='10,20,0'
    )

    # Estação sem fio 2
    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/24',
        position='20,20,0'
    )

    info('\n*** Criando ponto de acesso\n')

    # Ponto de acesso Wi-Fi
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='RedeWiFi',
        mode='g',
        channel='1',
        position='15,15,0',
        protocols='OpenFlow13'
    )

    info('\n*** Configurando propagação sem fio\n')

    # Configuração do modelo de propagação
    net.setPropagationModel(
        model='logDistance',
        exp=3
    )

    # Configuração dos parâmetros dos nós
    net.configureNodes()

    info('\n*** Construindo a rede\n')

    # Construção da topologia
    net.build()

    info('\n*** Iniciando controlador SDN\n')

    # Inicialização do controlador
    c0.start()

    info('\n*** Iniciando ponto de acesso\n')

    # Inicialização do ponto de acesso
    ap1.start([c0])

    info('\n*** Verificando associações Wi-Fi\n')

    # Exibição das informações de associação
    net.plotGraph(max_x=100, max_y=100)

    info('\n*** Rede iniciada com sucesso\n')

    info('\n*** Teste de conectividade entre as estações\n')

    # Teste de conectividade entre sta1 e sta2
    sta1.cmd('ping -c 3 10.0.0.2')

    info('\n*** Teste concluído\n')

    info('\n*** Iniciando CLI do Mininet-WiFi\n')

    # Interface interativa para experimentação
    CLI(net)

    info('\n*** Encerrando a rede\n')

    # Finalização da simulação
    net.stop()


if __name__ == '__main__':

    # Configuração do nível de log
    setLogLevel('info')

    # Execução da topologia
    topology()
