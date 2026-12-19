#!/usr/bin/python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Inicializa a instância do Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller, autoSetMacs=True)

    info("*** Criando os nós da rede\n")
    # Adiciona seis estações sem fio utilizando o endereçamento IP padrão do Mininet-WiFi (10.0.0.1/8 a 10.0.0.6/8)
    # Estações móveis (sta1 e sta4) têm suas posições definidas nos eventos de mobilidade
    sta1 = net.addStation('sta1', range=25)
    sta2 = net.addStation('sta2', position='15,40,0', range=25)
    sta3 = net.addStation('sta3', position='35,40,0', range=25)
    sta4 = net.addStation('sta4', range=25)
    sta5 = net.addStation('sta5', position='75,40,0', range=25)
    sta6 = net.addStation('sta6', position='95,40,0', range=25)

    # Adiciona dois pontos de acesso operando em canais não sobrepostos (1 e 11)
    ap1 = net.addAccessPoint('ap1', ssid='rede-hibrida', mode='g', channel='1', position='25,30,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='rede-hibrida', mode='g', channel='11', position='85,30,0', range=45)

    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    info("*** Configurando o modelo de propagação sem fio\n")
    # Define o modelo de atenuação de sinal para delimitar o alcance e o handover
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Configurando os nós sem fio\n")
    # Inicializa os módulos de rádio virtuais (mac80211_hwsim) e interfaces Wi-Fi
    net.configureNodes()

    info("*** Criando o enlace cabeado entre os pontos de acesso\n")
    # Interliga ap1 e ap2 via cabo Ethernet para permitir tráfego entre as células Wi-Fi
    net.addLink(ap1, ap2)

    info("*** Configurando a mobilidade das estações\n")
    # Inicia o controle de mobilidade da simulação no tempo 0
    net.startMobility(time=0)

    # Desloca sta1 da área de cobertura de ap1 (15,20,0) para a área de ap2 (95,20,0) entre t=1s e t=15s
    net.mobility(sta1, 'start', time=1, position='15,20,0')
    net.mobility(sta1, 'stop', time=15, position='95,20,0')

    # Desloca sta4 da área de cobertura de ap2 (95,25,0) para a área de ap1 (15,25,0) entre t=5s e t=22s
    net.mobility(sta4, 'start', time=5, position='95,25,0')
    net.mobility(sta4, 'stop', time=22, position='15,25,0')

    # Encerra o agendamento de eventos de mobilidade no tempo 23
    net.stopMobility(time=23)

    info("*** Construindo a topologia\n")
    # Constrói toda a estrutura lógica e as interfaces da rede emulada
    net.build()

    info("*** Iniciando controlador e pontos de acesso\n")
    # Ativa o controlador SDN e vincula ambos os pontos de acesso a ele
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre o prompt interativo do Mininet-WiFi para testes de conectividade e handover
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza a simulação e limpa as interfaces virtuais criadas
    net.stop()


if __name__ == '__main__':
    # Define o nível de log para acompanhamento detalhado no terminal
    setLogLevel('info')
    topology()
