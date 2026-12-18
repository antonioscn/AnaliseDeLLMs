#!/usr/bin/env python3

"""
Topologia simples no Mininet-WiFi:
- 2 estações sem fio (sta1 e sta2)
- 1 ponto de acesso (ap1) operando no canal 1
- 1 controlador SDN padrão (c0)
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    """Cria, configura, executa e encerra a topologia Wi-Fi."""

    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Adiciona as estações sem fio, o ponto de acesso e o controlador
    info("*** Criando os nós da topologia\n")
    sta1 = net.addStation(
        'sta1',
        mac='00:00:00:00:00:01',
        ip='10.0.0.1/8',
        position='30,50,0'
    )
    sta2 = net.addStation(
        'sta2',
        mac='00:00:00:00:00:02',
        ip='10.0.0.2/8',
        position='70,50,0'
    )
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='ssid-ap1',
        mode='g',
        channel='1',
        position='50,50,0',
        range=50
    )
    c0 = net.addController('c0')

    # Define o modelo de propagação do sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)

    # Configura os nós e interfaces sem fio
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Conecta as estações ao ponto de acesso via enlaces Wi-Fi
    info("*** Criando os enlaces sem fio\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Constrói a topologia e inicializa o controlador e o ponto de acesso
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    # Abre a interface de linha de comando (CLI) do Mininet-WiFi
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerra a rede e libera os recursos alocados
    info("*** Parando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
