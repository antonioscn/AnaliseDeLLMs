#!/usr/bin/env python3

# ============================================================
# IMPORTAÇÕES
# ============================================================

from mininet.log import setLogLevel, info
from mininet.node import Controller
from mininet.wifi.net import Mininet_wifi
from mininet.cli import CLI


def topology():

    # ========================================================
    # 1. CRIAÇÃO DA REDE
    # ========================================================

    net = Mininet_wifi(
        controller=Controller,
        autoAssociation=True
    )

    try:

        # ====================================================
        # 2. ADIÇÃO DO CONTROLADOR SDN
        # ====================================================

        info("*** Adicionando controlador SDN\n")

        c0 = net.addController(
            'c0',
            controller=Controller
        )

        # ====================================================
        # 3. ADIÇÃO DAS ESTAÇÕES SEM FIO
        # ====================================================

        info("*** Adicionando seis estações sem fio\n")

        # Estações inicialmente próximas do AP1

        sta1 = net.addStation(
            'sta1',
            position='10,20,0'
        )

        sta2 = net.addStation(
            'sta2',
            position='15,25,0'
        )

        sta3 = net.addStation(
            'sta3',
            position='20,20,0'
        )

        # Estações inicialmente próximas do AP2

        sta4 = net.addStation(
            'sta4',
            position='80,20,0'
        )

        sta5 = net.addStation(
            'sta5',
            position='85,25,0'
        )

        sta6 = net.addStation(
            'sta6',
            position='90,20,0'
        )

        # ====================================================
        # 4. ADIÇÃO DOS PONTOS DE ACESSO
        # ====================================================

        info("*** Adicionando pontos de acesso Wi-Fi\n")

        ap1 = net.addAccessPoint(
            'ap1',
            ssid='RedeWiFi1',
            mode='g',
            channel='1',
            position='15,20,0',
            range=50
        )

        ap2 = net.addAccessPoint(
            'ap2',
            ssid='RedeWiFi2',
            mode='g',
            channel='11',
            position='85,20,0',
            range=50
        )

        # ====================================================
        # 5. CONFIGURAÇÃO DOS NÓS SEM FIO
        # ====================================================

        info("*** Configurando nós sem fio\n")

        net.configureNodes()

        # ====================================================
        # 6. ENLACE CABEADO ENTRE OS PONTOS DE ACESSO
        # ====================================================

        info("*** Criando enlace Ethernet entre AP1 e AP2\n")

        net.addLink(
            ap1,
            ap2
        )

        # ====================================================
        # 7. CONFIGURAÇÃO DA MOBILIDADE
        # ====================================================

        info("*** Configurando mobilidade das estações\n")

        # Início do mecanismo de mobilidade
        net.startMobility(
            time=0
        )

        # ----------------------------------------------------
        # STA2: deslocamento da área do AP1 para AP2
        # ----------------------------------------------------

        net.mobility(
            sta2,
            'start',
            time=5,
            position='15,25,0'
        )

        net.mobility(
            sta2,
            'stop',
            time=35,
            position='85,25,0'
        )

        # ----------------------------------------------------
        # STA5: deslocamento da área do AP2 para AP1
        # ----------------------------------------------------

        net.mobility(
            sta5,
            'start',
            time=10,
            position='85,25,0'
        )

        net.mobility(
            sta5,
            'stop',
            time=45,
            position='15,25,0'
        )

        # ----------------------------------------------------
        # STA3: deslocamento adicional da área do AP1 para AP2
        # ----------------------------------------------------

        net.mobility(
            sta3,
            'start',
            time=15,
            position='20,20,0'
        )

        net.mobility(
            sta3,
            'stop',
            time=50,
            position='85,20,0'
        )

        # Finalização do mecanismo de mobilidade
        net.stopMobility(
            time=55
        )

        # ====================================================
        # 8. CONSTRUÇÃO DA REDE
        # ====================================================

        info("*** Construindo a rede\n")

        net.build()

        # ====================================================
        # 9. INICIALIZAÇÃO DO CONTROLADOR
        # ====================================================

        info("*** Iniciando controlador SDN\n")

        c0.start()

        # ====================================================
        # 10. INICIALIZAÇÃO DOS PONTOS DE ACESSO
        # ====================================================

        info("*** Iniciando pontos de acesso\n")

        ap1.start([c0])
        ap2.start([c0])

        # ====================================================
        # 11. INFORMAÇÕES DA TOPOLOGIA
        # ====================================================

        info("\n")
        info("*** TOPOLOGIA HÍBRIDA CONFIGURADA ***\n")
        info("*** Controlador: c0\n")
        info("*** AP1: Canal 1\n")
        info("*** AP2: Canal 11\n")
        info("*** Estações iniciais AP1: sta1, sta2, sta3\n")
        info("*** Estações iniciais AP2: sta4, sta5, sta6\n")
        info("*** Enlace cabeado: ap1 <--> ap2\n")
        info("*** Mobilidade: sta2, sta3 e sta5\n")
        info("\n")

        # ====================================================
        # 12. INTERFACE DE LINHA DE COMANDO
        # ====================================================

        info("*** Iniciando CLI do Mininet-WiFi\n")

        CLI(net)

    finally:

        # ====================================================
        # 13. ENCERRAMENTO DA REDE
        # ====================================================

        info("*** Encerrando a rede Mininet-WiFi\n")

        net.stop()


# ============================================================
# 14. EXECUÇÃO PRINCIPAL
# ============================================================

if __name__ == '__main__':

    setLogLevel('info')

    try:

        topology()

    except KeyboardInterrupt:

        info("\n*** Simulação interrompida pelo usuário\n")
