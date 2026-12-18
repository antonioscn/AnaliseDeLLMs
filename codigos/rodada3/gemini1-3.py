#!/usr/bin/env python3

"""
Simulação de rede Wi-Fi no Mininet-WiFi com:
- 2 pontos de acesso (ap1 e ap2) interligados por enlace cabeado
- 4 estações sem fio (sta1 e sta2 em ap1; sta3 e sta4 em ap2)
- 1 controlador SDN padrão (c0)
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    """Cria, configura, executa e encerra a topologia com dois APs."""

    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Adiciona as estações sem fio, os pontos de acesso e o controlador
    info("*** Criando os nós da topologia\n")
    sta1 = net.addStation(
        'sta1',
        mac='00:00:00:00:00:01',
        ip='10.0.0.1/8',
        position='20,50,0'
    )
    sta2 = net.addStation(
        'sta2',
        mac='00:00:00:00:00:02',
        ip='10.0.0.2/8',
        position='40,50,0'
    )
    sta3 = net.addStation(
        'sta3',
        mac='00:00:00:00:00:03',
        ip='10.0.0.3/8',
        position='80,50,0'
    )
    sta4 = net.addStation(
        'sta4',
        mac='00:00:00:00:00:04',
        ip='10.0.0.4/8',
        position='100,50,0'
    )

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='ssid-ap1',
        mode='g',
        channel='1',
        position='30,50,0',
        range=30
    )
    ap2 = net.addAccessPoint(
        'ap2',
        ssid='ssid-ap2',
        mode='g',
        channel='6',
        position='90,50,0',
        range=30
    )

    c0 = net.addController('c0')

    # Define o modelo de propagação do sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)

    # Configura os nós e interfaces sem fio
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Cria os enlaces sem fio (estações -> APs) e o enlace cabeado (ap1 <-> ap2)
    info("*** Criando os enlaces sem fio e cabeado\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)
    net.addLink(ap1, ap2)

    # Constrói a topologia e inicializa o controlador e os pontos de acesso
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abre a interface de linha de comando (CLI) do Mininet-WiFi
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerra a rede e libera os recursos alocados
    info("*** Parando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
