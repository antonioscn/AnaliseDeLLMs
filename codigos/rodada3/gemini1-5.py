#!/usr/bin/env python3

"""
Simulação de rede híbrida (cabeada + sem fio) com mobilidade no Mininet-WiFi:
- 2 pontos de acesso (ap1 no canal 1 e ap2 no canal 6) interligados por enlace cabeado
- 6 estações sem fio (sta1 a sta6) distribuídas entre os dois APs
- 1 controlador SDN padrão (c0)
- Mobilidade com handover automático entre áreas de cobertura (critério SSF)
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    """Cria, configura, executa e encerra a topologia híbrida com mobilidade."""

    # Inicializa a instância da rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Criação das 6 estações sem fio (sta1-sta3 na área do ap1; sta4-sta6 na área do ap2)
    info("*** Criando as estações sem fio\n")
    sta1 = net.addStation(
        'sta1',
        mac='00:00:00:00:00:01',
        ip='10.0.0.1/8',
        position='20,40,0',
        range=20
    )
    sta2 = net.addStation(
        'sta2',
        mac='00:00:00:00:00:02',
        ip='10.0.0.2/8',
        position='30,60,0',
        range=20
    )
    sta3 = net.addStation(
        'sta3',
        mac='00:00:00:00:00:03',
        ip='10.0.0.3/8',
        position='35,30,0',
        range=20
    )
    sta4 = net.addStation(
        'sta4',
        mac='00:00:00:00:00:04',
        ip='10.0.0.4/8',
        position='130,40,0',
        range=20
    )
    sta5 = net.addStation(
        'sta5',
        mac='00:00:00:00:00:05',
        ip='10.0.0.5/8',
        position='120,60,0',
        range=20
    )
    sta6 = net.addStation(
        'sta6',
        mac='00:00:00:00:00:06',
        ip='10.0.0.6/8',
        position='115,30,0',
        range=20
    )

    # Criação dos pontos de acesso com áreas de cobertura sobrepostas para permitir handover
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
        channel='6',
        position='110,50,0',
        range=45
    )

    # Criação do controlador SDN padrão
    info("*** Criando o controlador SDN\n")
    c0 = net.addController('c0')

    # Configuração do modelo de propagação do sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)

    # Configuração dos nós e interfaces sem fio
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Criação do enlace cabeado interligando os dois pontos de acesso
    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Configuração da mobilidade e do controle de associação (SSF - Strongest Signal First)
    info("*** Configurando a mobilidade entre os pontos de acesso\n")
    net.startMobility(time=0, ac_method='ssf')

    # sta1 e sta2 deslocam-se da área de cobertura do ap1 para o ap2
    net.mobility(sta1, 'start', time=2, position='20,40,0')
    net.mobility(sta1, 'stop', time=20, position='130,40,0')
    net.mobility(sta2, 'start', time=4, position='30,60,0')
    net.mobility(sta2, 'stop', time=22, position='120,60,0')

    # sta4 e sta5 deslocam-se da área de cobertura do ap2 para o ap1
    net.mobility(sta4, 'start', time=2, position='130,40,0')
    net.mobility(sta4, 'stop', time=20, position='20,40,0')
    net.mobility(sta5, 'start', time=4, position='120,60,0')
    net.mobility(sta5, 'stop', time=22, position='30,60,0')

    # Finaliza a janela de mobilidade após os deslocamentos
    net.stopMobility(time=25)

    # Construção da topologia e inicialização do controlador e dos pontos de acesso
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando (CLI) para testes de conectividade e handover
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento limpo da rede e liberação de recursos
    info("*** Parando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
