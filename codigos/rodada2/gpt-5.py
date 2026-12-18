#!/usr/bin/env python3

# Importações necessárias
from mininet.log import setLogLevel, info
from mininet.node import Controller
from mininet.link import TCLink
from mininet.wifi.net import Mininet_wifi
from mininet.cli import CLI


def topology():

    # Criação da rede híbrida com controlador SDN e associação automática
    net = Mininet_wifi(
        controller=Controller,
        link=TCLink,
        autoAssociation=True
    )

    try:

        # --------------------------------------------------
        # 1. Adição do controlador SDN
        # --------------------------------------------------

        info("*** Adicionando controlador SDN\n")

        c0 = net.addController(
            'c0',
            controller=Controller
        )

        # --------------------------------------------------
        # 2. Adição das seis estações sem fio
        # --------------------------------------------------

        info("*** Adicionando estações sem fio\n")

        # Estações inicialmente próximas do AP1
        sta1 = net.addStation(
            'sta1',
            ip='10.0.0.1/24',
            position='5,20,0'
        )

        sta2 = net.addStation(
            'sta2',
            ip='10.0.0.2/24',
            position='10,25,0'
        )

        sta3 = net.addStation(
            'sta3',
            ip='10.0.0.3/24',
            position='15,20,0'
        )

        # Estações inicialmente próximas do AP2
        sta4 = net.addStation(
            'sta4',
            ip='10.0.0.4/24',
            position='45,20,0'
        )

        sta5 = net.addStation(
            'sta5',
            ip='10.0.0.5/24',
            position='50,25,0'
        )

        sta6 = net.addStation(
            'sta6',
            ip='10.0.0.6/24',
            position='55,20,0'
        )

        # --------------------------------------------------
        # 3. Adição dos dois pontos de acesso Wi-Fi
        # --------------------------------------------------

        info("*** Adicionando pontos de acesso Wi-Fi\n")

        ap1 = net.addAccessPoint(
            'ap1',
            ssid='RedeWiFi1',
            mode='g',
            channel='1',
            position='10,20,0',
            range=30
        )

        ap2 = net.addAccessPoint(
            'ap2',
            ssid='RedeWiFi2',
            mode='g',
            channel='6',
            position='50,20,0',
            range=30
        )

        # --------------------------------------------------
        # 4. Configuração dos nós sem fio
        # --------------------------------------------------

        info("*** Configurando nós sem fio\n")

        net.configureNodes()

        # --------------------------------------------------
        # 5. Criação do enlace cabeado entre os APs
        # --------------------------------------------------

        info("*** Criando enlace Ethernet entre AP1 e AP2\n")

        net.addLink(
            ap1,
            ap2,
            cls=TCLink
        )

        # --------------------------------------------------
        # 6. Construção da rede
        # --------------------------------------------------

        info("*** Construindo a rede\n")

        net.build()

        # --------------------------------------------------
        # 7. Inicialização do controlador SDN
        # --------------------------------------------------

        info("*** Iniciando controlador SDN\n")

        c0.start()

        # --------------------------------------------------
        # 8. Inicialização dos pontos de acesso
        # --------------------------------------------------

        info("*** Iniciando pontos de acesso\n")

        ap1.start([c0])
        ap2.start([c0])

        # --------------------------------------------------
        # 9. Configuração do encaminhamento Ethernet
        # --------------------------------------------------

        info("*** Configurando encaminhamento nos APs\n")

        # Habilita encaminhamento L2 com aprendizado de MAC
        # utilizando a ação NORMAL do Open vSwitch.

        ap1.cmd(
            'ovs-ofctl add-flow ap1 "priority=0,actions=NORMAL"'
        )

        ap2.cmd(
            'ovs-ofctl add-flow ap2 "priority=0,actions=NORMAL"'
        )

        # --------------------------------------------------
        # 10. Configuração da mobilidade das estações
        # --------------------------------------------------

        info("*** Configurando mobilidade das estações\n")

        # Início do mecanismo de mobilidade
        net.startMobility(time=0)

        # sta3 desloca-se da área do AP1 para a área do AP2
        net.mobility(
            sta3,
            'start',
            time=5,
            position='15,20,0'
        )

        net.mobility(
            sta3,
            'stop',
            time=25,
            position='45,20,0'
        )

        # sta4 desloca-se da área do AP2 para a área do AP1
        net.mobility(
            sta4,
            'start',
            time=5,
            position='45,20,0'
        )

        net.mobility(
            sta4,
            'stop',
            time=25,
            position='15,20,0'
        )

        # Finalização do mecanismo de mobilidade
        net.stopMobility(time=30)

        # --------------------------------------------------
        # 11. Informações da topologia
        # --------------------------------------------------

        info("\n*** TOPOLOGIA CONFIGURADA ***\n")

        info("*** Controlador: c0\n")
        info("*** AP1: Canal 1 - RedeWiFi1\n")
        info("*** AP2: Canal 6 - RedeWiFi2\n")

        info("*** Estações iniciais do AP1: sta1, sta2, sta3\n")
        info("*** Estações iniciais do AP2: sta4, sta5, sta6\n")

        info("*** Enlace cabeado: ap1 <--> ap2\n")

        info("*** Mobilidade: sta3 e sta4\n")

        # --------------------------------------------------
        # 12. Abertura da interface de linha de comando
        # --------------------------------------------------

        info("*** Iniciando CLI do Mininet-WiFi\n")

        CLI(net)

    finally:

        # --------------------------------------------------
        # 13. Encerramento da rede
        # --------------------------------------------------

        info("*** Encerrando a rede Mininet-WiFi\n")

        net.stop()


# --------------------------------------------------
# 14. Função principal
# --------------------------------------------------

if __name__ == '__main__':

    setLogLevel('info')

    try:
        topology()

    except KeyboardInterrupt:
        info("\n*** Simulação interrompida pelo usuário\n")
