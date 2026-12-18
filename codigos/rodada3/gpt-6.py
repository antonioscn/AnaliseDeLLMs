#!/usr/bin/env python3

# ============================================================
# IMPORTAÇÃO DAS BIBLIOTECAS
# ============================================================

from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


# ============================================================
# DEFINIÇÃO DA TOPOLOGIA
# ============================================================

def topology():

    # Criação da rede Mininet-WiFi
    # allAutoAssociation habilita associação automática
    # inclusive durante os processos de mobilidade

    net = Mininet_wifi(
        controller=Controller,
        accessPoint=OVSKernelAP,
        autoAssociation=True,
        allAutoAssociation=True
    )

    try:

        # ====================================================
        # CRIAÇÃO DO CONTROLADOR SDN
        # ====================================================

        info('\n*** Criando controlador SDN\n')

        c0 = net.addController(
            'c0',
            controller=Controller
        )

        # ====================================================
        # CRIAÇÃO DAS ESTAÇÕES SEM FIO
        # ====================================================

        info('\n*** Criando seis estações sem fio\n')

        # Estações inicialmente próximas ao AP1

        sta1 = net.addStation(
            'sta1',
            position='15,30,0'
        )

        sta2 = net.addStation(
            'sta2',
            position='20,50,0'
        )

        sta3 = net.addStation(
            'sta3',
            position='15,70,0'
        )

        # Estações inicialmente próximas ao AP2

        sta4 = net.addStation(
            'sta4',
            position='105,30,0'
        )

        sta5 = net.addStation(
            'sta5',
            position='100,50,0'
        )

        sta6 = net.addStation(
            'sta6',
            position='105,70,0'
        )

        # ====================================================
        # CRIAÇÃO DOS PONTOS DE ACESSO
        # ====================================================

        info('\n*** Criando pontos de acesso Wi-Fi\n')

        # Primeiro ponto de acesso
        # Canal 1

        ap1 = net.addAccessPoint(
            'ap1',
            ssid='RedeHibrida',
            mode='g',
            channel='1',
            position='30,50,0',
            range=50
        )

        # Segundo ponto de acesso
        # Canal 11

        ap2 = net.addAccessPoint(
            'ap2',
            ssid='RedeHibrida',
            mode='g',
            channel='11',
            position='90,50,0',
            range=50
        )

        # ====================================================
        # CONFIGURAÇÃO DO MODELO DE PROPAGAÇÃO
        # ====================================================

        info('\n*** Configurando modelo de propagação\n')

        net.setPropagationModel(
            model='logDistance',
            exp=3
        )

        # ====================================================
        # CONFIGURAÇÃO DOS NÓS SEM FIO
        # ====================================================

        info('\n*** Configurando nós sem fio\n')

        net.configureNodes()

        # ====================================================
        # CRIAÇÃO DO ENLACE CABEADO
        # ====================================================

        info('\n*** Interligando os pontos de acesso\n')

        # Enlace cabeado entre os dois APs
        # Permite encaminhamento de quadros entre os APs

        net.addLink(
            ap1,
            ap2
        )

        # ====================================================
        # CONFIGURAÇÃO DA MOBILIDADE
        # ====================================================

        info('\n*** Configurando mobilidade das estações\n')

        # Inicialização do mecanismo de mobilidade
        # SSF: Strongest Signal First

        net.startMobility(
            time=0,
            ac_method='ssf'
        )

        # ----------------------------------------------------
        # MOBILIDADE DA STA2: AP1 -> AP2
        # ----------------------------------------------------

        # Início do movimento no segundo 5
        # Posição inicial: 20,50,0

        net.mobility(
            sta2,
            'start',
            time=5,
            position='20,50,0'
        )

        # Final do movimento no segundo 35
        # Posição final próxima ao AP2

        net.mobility(
            sta2,
            'stop',
            time=35,
            position='100,50,0'
        )

        # ----------------------------------------------------
        # MOBILIDADE DA STA5: AP2 -> AP1
        # ----------------------------------------------------

        # Início do movimento no segundo 10
        # Posição inicial: 100,50,0

        net.mobility(
            sta5,
            'start',
            time=10,
            position='100,50,0'
        )

        # Final do movimento no segundo 45
        # Posição final próxima ao AP1

        net.mobility(
            sta5,
            'stop',
            time=45,
            position='20,50,0'
        )

        # Encerramento do período de mobilidade
        # Após a conclusão dos dois movimentos

        net.stopMobility(
            time=46
        )

        # ====================================================
        # CONSTRUÇÃO DA REDE
        # ====================================================

        info('\n*** Construindo a topologia\n')

        net.build()

        # ====================================================
        # INICIALIZAÇÃO DO CONTROLADOR SDN
        # ====================================================

        info('\n*** Inicializando controlador c0\n')

        c0.start()

        # ====================================================
        # INICIALIZAÇÃO DOS PONTOS DE ACESSO
        # ====================================================

        info('\n*** Inicializando pontos de acesso\n')

        ap1.start([c0])
        ap2.start([c0])

        # Aguarda a conexão dos pontos de acesso
        # com o controlador SDN

        net.waitConnected(timeout=10)

        # ====================================================
        # INFORMAÇÕES DA TOPOLOGIA
        # ====================================================

        info('\n*** Topologia híbrida inicializada\n')

        info('\n*** Distribuição inicial das estações\n')

        info('AP1: sta1, sta2 e sta3\n')
        info('AP2: sta4, sta5 e sta6\n')

        info('\n*** Configuração da mobilidade\n')

        info('sta2: AP1 -> AP2 | início: 5s | fim: 35s\n')
        info('sta5: AP2 -> AP1 | início: 10s | fim: 45s\n')

        info('\n*** Endereçamento IP automático do Mininet-WiFi\n')

        for sta in [sta1, sta2, sta3, sta4, sta5, sta6]:
            info(
                '%s: %s\n' % (
                    sta.name,
                    sta.params['ip']
                )
            )

        # ====================================================
        # INTERFACE DE LINHA DE COMANDO
        # ====================================================

        info('\n*** Iniciando interface CLI\n')

        CLI(net)

    finally:

        # ====================================================
        # ENCERRAMENTO DA SIMULAÇÃO
        # ====================================================

        info('\n*** Encerrando rede Mininet-WiFi\n')

        net.stop()


# ============================================================
# EXECUÇÃO PRINCIPAL
# ============================================================

if __name__ == '__main__':

    setLogLevel('info')

    topology()
