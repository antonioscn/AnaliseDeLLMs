#!/usr/bin/python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Inicializa a rede Mininet-WiFi utilizando o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    info("*** Criando os nós da rede\n")
    # Adiciona as duas estações sem fio com endereços IP e coordenadas espaciais
    sta1 = net.addStation('sta1', ip='10.0.0.1/8', position='15,20,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/8', position='35,20,0')

    # Adiciona o ponto de acesso operando no padrão 802.11g e canal 1
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1', position='25,30,0')

    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    info("*** Configurando o modelo de propagação\n")
    # Define o modelo de propagação do sinal sem fio
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Criando os enlaces sem fio\n")
    # Conecta ambas as estações ao ponto de acesso via Wi-Fi
    net.configureNodes()
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info("*** Configurando os nós sem fio\n")
    # Configura os rádios virtuais e interfaces Wi-Fi das estações e do AP

    info("*** Construindo a topologia\n")
    # Constrói a topologia da rede emulada
    net.build()

    info("*** Iniciando o controlador e o ponto de acesso\n")
    # Inicia o controlador SDN e associa o ponto de acesso a ele
    c0.start()
    ap1.start([c0])

    info("*** Executando a interface de linha de comando (CLI)\n")
    # Abre o prompt interativo do Mininet-WiFi para testes (ex: sta1 ping sta2)
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza a simulação e limpa as interfaces virtuais criadas
    net.stop()


if __name__ == '__main__':
    # Configura o nível de exibição das mensagens de log
    setLogLevel('info')
    topology()
