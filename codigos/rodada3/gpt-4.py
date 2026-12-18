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

    # Estações associadas ao primeiro ponto de acesso
    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/24',
        position='10,20,0',
        ap='ap1'
    )

    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/24',
        position='20,20,0',
        ap='ap1'
    )

    # Estações associadas ao segundo ponto de acesso
    sta3 = net.addStation(
        'sta3',
        ip='10.0.0.3/24',
        position='70,20,0',
        ap='ap2'
    )

    sta4 = net.addStation(
        'sta4',
        ip='10.0.0.4/24',
        position='80,20,0',
        ap='ap2'
    )

    info('\n*** Criando pontos de acesso Wi-Fi\n')

    # Primeiro ponto de acesso: canal 1
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='RedeWiFi1',
        mode='g',
        channel='1',
        position='15,15,0',
        protocols='OpenFlow13'
    )

    # Segundo ponto de acesso: canal 6
    ap2 = net.addAccessPoint(
        'ap2',
        ssid='RedeWiFi2',
        mode='g',
        channel='6',
        position='75,15,0',
        protocols='OpenFlow13'
    )

    info('\n*** Configurando modelo de propagação\n')

    # Configuração do modelo de propagação do sinal
    net.setPropagationModel(
        model='logDistance',
        exp=3
    )

    info('\n*** Configurando os nós sem fio\n')

    # Configuração das interfaces e parâmetros wireless
    net.configureNodes()

    info('\n*** Criando enlace cabeado entre os pontos de acesso\n')

    # Enlace cabeado entre ap1 e ap2
    net.addLink(
        ap1,
        ap2
    )

    info('\n*** Construindo a rede\n')

    # Construção da topologia
    net.build()

    info('\n*** Inicializando controlador SDN\n')

    # Inicialização do controlador
    c0.start()

    info('\n*** Inicializando pontos de acesso\n')

    # Inicialização dos pontos de acesso associados ao controlador
    ap1.start([c0])
    ap2.start([c0])

    info('\n*** Topologia iniciada com sucesso\n')

    info('\n*** Verificando associações das estações\n')

    # Exibição das informações de associação
    for sta in [sta1, sta2, sta3, sta4]:
        info(
            '\nEstação: %s\n' % sta.name
        )
        info(
            sta.cmd('iw dev sta%d-wlan0 link' % int(sta.name[3:]))
        )

    info('\n*** Iniciando interface de linha de comando\n')

    # Interface interativa do Mininet-WiFi
    CLI(net)

    info('\n*** Encerrando a simulação\n')

    # Finalização da rede
    net.stop()


if __name__ == '__main__':

    # Configuração do nível de mensagens
    setLogLevel('info')

    # Execução da topologia
    topology()
