#!/usr/bin/env python3

"""
Simulação de rede Wi-Fi no Mininet-WiFi com:
- 2 pontos de acesso (ap1 no canal 1 e ap2 no canal 6) interligados via enlace cabeado
- 4 estações sem fio posicionadas para associação específica (sta1/sta2 -> ap1; sta3/sta4 -> ap2)
- 1 controlador SDN padrão (c0)
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    """Cria, configura, executa e encerra a topologia com dois APs não interferentes."""

    # Inicializa a instância da rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Criação das estações sem fio com posições dentro da área de cobertura de cada AP
    info("*** Criando as estações sem fio\n")
    sta1 = net.addStation(
        'sta1',
        mac='00:00:00:00:00:01',
        ip='10.0.0.1/8',
        position='20,50,0',
        range=20
    )
    sta2 = net.addStation(
        'sta2',
        mac='00:00:00:00:00:02',
        ip='10.0.0.2/8',
        position='40,50,0',
        range=20
    )
    sta3 = net.addStation(
        'sta3',
        mac='00:00:00:00:00:03',
        ip='10.0.0.3/8',
        position='110,50,0',
        range=20
    )
    sta4 = net.addStation(
        'sta4',
        mac='00:00:00:00:00:04',
        ip='10.0.0.4/8',
        position='130,50,0',
        range=20
    )

    # Criação dos pontos de acesso em canais não interferentes (canal 1 e canal 6)
    info("*** Criando os pontos de acesso\n")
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
        position='120,50,0',
        range=30
    )

    # Criação do controlador SDN padrão
    info("*** Criando o controlador SDN\n")
    c0 = net.addController('c0')

    # Configuração do modelo de propagação do sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)

    # Configuração das interfaces e associação das estações conforme posição e alcance
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Criação do enlace cabeado interligando os dois pontos de acesso
    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Construção da topologia e inicialização do controlador e dos pontos de acesso
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando (CLI) para verificação e testes
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da simulação e limpeza dos recursos
    info("*** Parando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
