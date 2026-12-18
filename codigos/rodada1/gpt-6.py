
#!/usr/bin/env python3

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mininet.wifi.net import Mininet_wifi
from mininet.wifi.node import OVSKernelAP
from mininet.cli import CLI

def topology():

    # Criação da rede Mininet-WiFi
    net = Mininet_wifi(
        controller=Controller,
        accessPoint=OVSKernelAP
    )

    # Criação do controlador SDN padrão
    info("*** Criando controlador SDN\n")

    c0 = net.addController(
        'c0',
        controller=Controller
    )

    # Criação das seis estações sem fio
    # Os endereços IP são atribuídos automaticamente

    info("*** Criando estações sem fio\n")

    sta1 = net.addStation(
        'sta1',
        position='15,40,0'
    )

    sta2 = net.addStation(
        'sta2',
        position='20,50,0'
    )

    sta3 = net.addStation(
        'sta3',
        position='25,60,0'
    )

    sta4 = net.addStation(
        'sta4',
        position='75,40,0'
    )

    sta5 = net.addStation(
        'sta5',
        position='80,50,0'
    )

    sta6 = net.addStation(
        'sta6',
        position='85,60,0'
    )

    # Criação dos pontos de acesso Wi-Fi
    # Ambos utilizam o mesmo SSID para permitir mobilidade

    info("*** Criando pontos de acesso\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='rede_hibrida',
        mode='g',
        channel='1',
        position='20,50,0',
        range=40
    )

    ap2 = net.addAccessPoint(
        'ap2',
        ssid='rede_hibrida',
        mode='g',
        channel='11',
        position='80,50,0',
        range=40
    )

    # Associação inicial das estações aos pontos de acesso
    # ap1: sta1, sta2 e sta3
    # ap2: sta4, sta5 e sta6

    info("*** Configurando associações iniciais\n")

    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)

    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    # Enlace cabeado entre os pontos de acesso

    info("*** Criando enlace cabeado entre ap1 e ap2\n")

    net.addLink(ap1, ap2)

    # Configuração do modelo de propagação

    info("*** Configurando modelo de propagação\n")

    net.setPropagationModel(
        model='logDistance',
        exp=3
    )

    # Configuração do mecanismo de associação
    # SSF: associação baseada na intensidade do sinal recebido

    info("*** Configurando controle de associação\n")

    net.setAssociationCtrl('ssf')

    # Configuração dos nós sem fio

    info("*** Configurando nós sem fio\n")

    net.configureNodes()

    # Configuração da mobilidade das estações
    # As trajetórias são programadas com tempos distintos

    info("*** Configurando mobilidade das estações\n")

    net.startMobility(time=0)

    # Estações inicialmente associadas ao ap1
    # Movimentação em direção à área de cobertura do ap2

    net.mobility(
        sta1,
        'start',
        time=2,
        position='15,40,0'
    )

    net.mobility(
        sta1,
        'stop',
        time=25,
        position='80,40,0'
    )

    net.mobility(
        sta2,
        'start',
        time=5,
        position='20,50,0'
    )

    net.mobility(
        sta2,
        'stop',
        time=30,
        position='80,50,0'
    )

    net.mobility(
        sta3,
        'start',
        time=8,
        position='25,60,0'
    )

    net.mobility(
        sta3,
        'stop',
        time=35,
        position='80,60,0'
    )

    # Estações inicialmente associadas ao ap2
    # Movimentação em direção à área de cobertura do ap1

    net.mobility(
        sta4,
        'start',
        time=3,
        position='75,40,0'
    )

    net.mobility(
        sta4,
        'stop',
        time=28,
        position='20,40,0'
    )

    net.mobility(
        sta5,
        'start',
        time=6,
        position='80,50,0'
    )

    net.mobility(
        sta5,
        'stop',
        time=33,
        position='20,50,0'
    )

    net.mobility(
        sta6,
        'start',
        time=10,
        position='85,60,0'
    )

    net.mobility(
        sta6,
        'stop',
        time=38,
        position='20,60,0'
    )

    # Encerramento da programação de mobilidade

    net.stopMobility(time=40)

    # Construção da rede

    info("*** Construindo a topologia\n")

    net.build()

    # Inicialização do controlador SDN

    info("*** Iniciando controlador SDN\n")

    c0.start()

    # Inicialização dos pontos de acesso associados ao controlador

    info("*** Iniciando pontos de acesso\n")

    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando

    info("*** Topologia inicializada\n")
    info("*** Mobilidade programada entre ap1 e ap2\n")
    info("*** Iniciando interface de linha de comando\n")

    try:
        CLI(net)

    except KeyboardInterrupt:
        info("*** Interrupção solicitada pelo usuário\n")

    finally:
        # Encerramento da rede e dos recursos

        info("*** Encerrando rede Mininet-WiFi\n")

        net.stop()

if __name__ == '__main__':

    # Configuração do nível de log

    setLogLevel('info')

    # Execução da topologia

    topology()

