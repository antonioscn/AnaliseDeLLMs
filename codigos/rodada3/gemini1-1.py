#!/usr/bin/env python3

"""
Simulação de rede Wi-Fi básica no Mininet-WiFi com:
- 2 estações sem fio (sta1, sta2)
- 1 ponto de acesso (ap1)
- 1 controlador SDN (c0)
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    """Cria, configura e executa a topologia de rede sem fio."""

    # Inicializa a instância da rede com controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Criação dos nós da topologia (estações, ponto de acesso e controlador)
    info("*** Criando os nós da rede\n")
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

    # Configuração do modelo de propagação de sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)

    # Configuração das interfaces e parâmetros dos nós Wi-Fi
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Associação das estações ao ponto de acesso via enlaces sem fio
    info("*** Criando os enlaces sem fio\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Construção e inicialização da rede, controlador e ponto de acesso
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    # Execução da interface de linha de comando (CLI) para testes
    info("*** Executando a CLI (teste com: sta1 ping -c 4 sta2)\n")
    CLI(net)

    # Encerramento limpo da emulação
    info("*** Parando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
