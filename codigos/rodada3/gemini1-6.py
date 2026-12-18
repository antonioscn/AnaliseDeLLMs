#!/usr/bin/env python3

"""
Topologia híbrida com mobilidade no Mininet-WiFi:
- 2 pontos de acesso (ap1 no canal 1 e ap2 no canal 11) interligados via enlace cabeado
- 6 estações sem fio (sta1-sta3 inicialmente em ap1; sta4-sta6 inicialmente em ap2)
- Endereçamento IP padrão automático do Mininet-WiFi
- 1 controlador SDN padrão (c0)
- Mobilidade bidirecional entre áreas de cobertura com tempos distintos de início e parada
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    """Cria, configura, executa e encerra a topologia híbrida com mobilidade."""

    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Criação das estações sem fio usando o endereçamento IP padrão do Mininet-WiFi
    info("*** Criando as estações sem fio\n")
    sta1 = net.addStation(
        'sta1',
        mac='00:00:00:00:00:01',
        position='20,40,0',
        range=20
    )
    sta2 = net.addStation(
        'sta2',
        mac='00:00:00:00:00:02',
        position='30,65,0',
        range=20
    )
    sta3 = net.addStation(
        'sta3',
        mac='00:00:00:00:00:03',
        position='40,30,0',
        range=20
    )
    sta4 = net.addStation(
        'sta4',
        mac='00:00:00:00:00:04',
        position='130,40,0',
        range=20
    )
    sta5 = net.addStation(
        'sta5',
        mac='00:00:00:00:00:05',
        position='120,65,0',
        range=20
    )
    sta6 = net.addStation(
        'sta6',
        mac='00:00:00:00:00:06',
        position='110,30,0',
        range=20
    )

    # Criação dos pontos de acesso em canais não interferentes (canal 1 e canal 11)
    info("*** Criando os pontos de acesso\n")
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='ssid-ap1',
        mode='g',
        channel='1',
        position='40,50,0',
        range=45
    )
    ap2 = net.addAccessPoint(
        'ap2',
        ssid='ssid-ap2',
        mode='g',
        channel='11',
        position='110,50,0',
        range=45
    )

    # Criação do controlador SDN padrão
    info("*** Criando o controlador SDN\n")
    c0 = net.addController('c0')

    # Configuração do modelo de propagação do sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)

    # Configuração das interfaces e parâmetros dos nós sem fio
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Criação do enlace cabeado interligando ap1 e ap2
    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Configuração da mobilidade com associação pelo sinal mais forte (SSF)
    info("*** Configurando a mobilidade das estações\n")
    net.startMobility(time=0, ac_method='ssf')

    # sta1 desloca-se da área de cobertura de ap1 para ap2 (t=2s até t=18s)
    net.mobility(sta1, 'start', time=2, position='20,40,0')
    net.mobility(sta1, 'stop', time=18, position='130,40,0')

    # sta4 desloca-se da área de cobertura de ap2 para ap1 (t=5s até t=22s)
    net.mobility(sta4, 'start', time=5, position='130,40,0')
    net.mobility(sta4, 'stop', time=22, position='20,40,0')

    # Encerramento da janela de mobilidade após a conclusão dos deslocamentos
    net.stopMobility(time=25)

    # Construção da topologia e inicialização do controlador e dos pontos de acesso
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando (CLI) do Mininet-WiFi
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento limpo da rede e liberação dos recursos
    info("*** Parando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
