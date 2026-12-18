#!/usr/bin/env python3

# Importação das bibliotecas necessárias
from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():

    # Criação da rede Mininet-WiFi
    net = Mininet_wifi(
        controller=Controller,
        accessPoint=OVSKernelAP,
        autoAssociation=True,
        allAutoAssociation=True
    )

    try:

        info('\n*** Criando controlador SDN\n')

        # Adição do controlador padrão
        c0 = net.addController(
            'c0',
            controller=Controller
        )

        info('\n*** Criando seis estações sem fio\n')

        # Estações inicialmente próximas ao AP1
        sta1 = net.addStation(
            'sta1',
            ip='10.0.0.1/24',
            position='10,10,0'
        )

        sta2 = net.addStation(
            'sta2',
            ip='10.0.0.2/24',
            position='20,35,0'
        )

        # Estações inicialmente próximas ao AP2
        sta3 = net.addStation(
            'sta3',
            ip='10.0.0.3/24',
            position='80,35,0'
        )

        sta4 = net.addStation(
            'sta4',
            ip='10.0.0.4/24',
            position='90,10,0'
        )

        # Estação móvel inicialmente próxima ao AP1
        sta5 = net.addStation(
            'sta5',
            ip='10.0.0.5/24',
            position='30,10,0'
        )

        # Estação móvel inicialmente próxima ao AP2
        sta6 = net.addStation(
            'sta6',
            ip='10.0.0.6/24',
            position='70,30,0'
        )

        info('\n*** Criando pontos de acesso Wi-Fi\n')

        # Primeiro ponto de acesso
        ap1 = net.addAccessPoint(
            'ap1',
            ssid='RedeHibrida',
            mode='g',
            channel='1',
            position='20,20,0',
            range=45,
            protocols='OpenFlow10'
        )

        # Segundo ponto de acesso
        ap2 = net.addAccessPoint(
            'ap2',
            ssid='RedeHibrida',
            mode='g',
            channel='6',
            position='80,20,0',
            range=45,
            protocols='OpenFlow10'
        )

        info('\n*** Configurando modelo de propagação\n')

        # Modelo de propagação do sinal
        net.setPropagationModel(
            model='logDistance',
            exp=3.5
        )

        info('\n*** Configurando os nós sem fio\n')

        # Configuração das interfaces e associações wireless
        net.configureNodes()

        info('\n*** Criando enlace cabeado entre os APs\n')

        # Interligação cabeada entre os pontos de acesso
        net.addLink(
            ap1,
            ap2
        )

        info('\n*** Configurando mobilidade das estações\n')

        # Inicialização da mobilidade com associação
        # baseada no sinal mais forte disponível
        net.startMobility(
            time=0,
            ac_method='ssf'
        )

        # sta5 atravessa a área de cobertura do AP1
        # e se desloca até a região do AP2
        net.mobility(
            sta5,
            'start',
            time=5,
            position='30,10,0'
        )

        net.mobility(
            sta5,
            'stop',
            time=35,
            position='90,10,0'
        )

        # sta6 realiza o movimento inverso
        # saindo da região do AP2 em direção ao AP1
        net.mobility(
            sta6,
            'start',
            time=5,
            position='70,30,0'
        )

        net.mobility(
            sta6,
            'stop',
            time=35,
            position='10,30,0'
        )

        # Encerramento do período de mobilidade
        net.stopMobility(
            time=36
        )

        info('\n*** Construindo a rede\n')

        # Construção da topologia
        net.build()

        info('\n*** Inicializando controlador SDN\n')

        # Inicialização do controlador
        c0.start()

        info('\n*** Inicializando pontos de acesso\n')

        # Inicialização dos APs associados ao controlador
        ap1.start([c0])
        ap2.start([c0])

        info('\n*** Configurando encaminhamento OpenFlow\n')

        # Regra de encaminhamento L2 no primeiro AP
        ap1.cmd(
            'ovs-ofctl add-flow ap1 '
            '"priority=0,actions=NORMAL"'
        )

        # Regra de encaminhamento L2 no segundo AP
        ap2.cmd(
            'ovs-ofctl add-flow ap2 '
            '"priority=0,actions=NORMAL"'
        )

        info('\n*** Rede híbrida iniciada com sucesso\n')

        info('\n*** Distribuição inicial das estações\n')

        info('AP1: sta1, sta2 e sta5\n')
        info('AP2: sta3, sta4 e sta6\n')

        info('\n*** Mobilidade programada\n')

        info('sta5: AP1 -> AP2\n')
        info('sta6: AP2 -> AP1\n')

        info('\n*** Iniciando interface CLI\n')

        # Interface de linha de comando
        CLI(net)

    finally:

        info('\n*** Encerrando a simulação\n')

        # Finalização segura da rede
        net.stop()


if __name__ == '__main__':

    # Configuração do nível de mensagens
    setLogLevel('info')

    # Execução da topologia
    topology()
