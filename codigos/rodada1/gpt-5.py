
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

    # Criação do controlador SDN
    info("*** Criando controlador SDN\n")

    c0 = net.addController(
        'c0',
        controller=Controller
    )

    # Criação das seis estações sem fio
    info("*** Criando estações sem fio\n")

    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/24',
        position='10,45,0'
    )

    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/24',
        position='15,50,0'
    )

    sta3 = net.addStation(
        'sta3',
        ip='10.0.0.3/24',
        position='20,55,0'
    )

    sta4 = net.addStation(
        'sta4',
        ip='10.0.0.4/24',
        position='80,45,0'
    )

    sta5 = net.addStation(
        'sta5',
        ip='10.0.0.5/24',
        position='85,50,0'
    )

    sta6 = net.addStation(
        'sta6',
        ip='10.0.0.6/24',
        position='90,55,0'
    )

    # Criação dos pontos de acesso Wi-Fi
    info("*** Criando pontos de acesso\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='rede_hibrida',
        mode='g',
        channel='1',
        position='20,50,0',
        range=35
    )

    ap2 = net.addAccessPoint(
        'ap2',
        ssid='rede_hibrida',
        mode='g',
        channel='6',
        position='80,50,0',
        range=35
    )

    # Configuração do enlace cabeado entre os pontos de acesso
    info("*** Criando enlace cabeado entre ap1 e ap2\n")

    net.addLink(ap1, ap2)

    # Configuração do modelo de propagação
    info("*** Configurando modelo de propagação\n")

    net.setPropagationModel(
        model='logDistance',
        exp=3
    )

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")

    net.configureNodes()

    # Construção da topologia
    info("*** Construindo a rede\n")

    net.build()

    # Inicialização do controlador SDN
    info("*** Iniciando controlador SDN\n")

    c0.start()

    # Inicialização dos pontos de acesso
    info("*** Iniciando pontos de acesso\n")

    ap1.start([c0])
    ap2.start([c0])

    # Inicialização do cenário de mobilidade
    info("*** Iniciando mobilidade das estações\n")

    net.startMobility(time=0)

    # Mobilidade das estações inicialmente associadas ao ap1
    # As estações atravessam a área de cobertura em direção ao ap2

    net.mobility(
        sta1,
        'start',
        time=1,
        position='10,45,0'
    )

    net.mobility(
        sta1,
        'stop',
        time=30,
        position='90,45,0'
    )

    net.mobility(
        sta2,
        'start',
        time=1,
        position='15,50,0'
    )

    net.mobility(
        sta2,
        'stop',
        time=30,
        position='85,50,0'
    )

    net.mobility(
        sta3,
        'start',
        time=1,
        position='20,55,0'
    )

    net.mobility(
        sta3,
        'stop',
        time=30,
        position='80,55,0'
    )

    # Mobilidade das estações inicialmente associadas ao ap2
    # As estações atravessam a área de cobertura em direção ao ap1

    net.mobility(
        sta4,
        'start',
        time=1,
        position='90,45,0'
    )

    net.mobility(
        sta4,
        'stop',
        time=30,
        position='10,45,0'
    )

    net.mobility(
        sta5,
        'start',
        time=1,
        position='85,50,0'
    )

    net.mobility(
        sta5,
        'stop',
        time=30,
        position='15,50,0'
    )

    net.mobility(
        sta6,
        'start',
        time=1,
        position='80,55,0'
    )

    net.mobility(
        sta6,
        'stop',
        time=30,
        position='20,55,0'
    )

    # Finalização do cenário de mobilidade
    net.stopMobility(time=40)

    # Abertura da interface de linha de comando
    info("*** Topologia inicializada\n")
    info("*** Mobilidade programada para as estações\n")
    info("*** Iniciando interface de linha de comando\n")

    try:
        CLI(net)

    except KeyboardInterrupt:
        info("*** Interrupção solicitada pelo usuário\n")

    finally:
        # Encerramento da rede
        info("*** Encerrando rede Mininet-WiFi\n")
        net.stop()

if __name__ == '__main__':

    # Configuração do nível de log
    setLogLevel('info')

    # Execução da topologia
    topology()

