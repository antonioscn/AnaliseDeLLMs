```python
#!/usr/bin/env python

'Exemplo de uma rede híbrida'

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    "Cria a rede."
    net = Mininet_wifi()

    info("*** Criando os nós\n")
    sta1 = net.addStation('sta1', ip='10.0.0.2/8', position='15,30,0')
    sta2 = net.addStation('sta2', ip='10.0.0.3/8', position='30,30,0')
    sta3 = net.addStation('sta3', ip='10.0.0.4/8', position='45,30,0')
    sta4 = net.addStation('sta4', ip='10.0.0.5/8', position='10,45,0')
    sta5 = net.addStation('sta5', ip='10.0.0.6/8', position='25,45,0')
    sta6 = net.addStation('sta6', ip='10.0.0.7/8', position='40,45,0')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel="1", position='5,30,0')
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel="11", position='50,30,0')
    s1 = net.addSwitch('s1')
    c0 = net.addController('c0')

    info("*** Configurando os nós\n")
    net.configureNodes()

    info("*** Associando as estações aos APs\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    info("*** Criando o enlace entre os APs\n")
    net.addLink(ap1, s1)
    net.addLink(ap2, s1)

    # Configuração de mobilidade
    net.startMobility(time=0)
    net.mobility(sta4, 'start', time=1, position='30,45,0')
    net.mobility(sta5, 'start', time=2, position='45,45,0')
    net.mobility(sta6, 'start', time=3, position='60,45,0')
    net.mobility(sta4, 'stop', time=10, position='5,45,0')
    net.mobility(sta5, 'stop', time=10, position='20,45,0')
    net.mobility(sta6, 'stop', time=10, position='35,45,0')
    net.stopMobility(time=11)

    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])
    s1.start([c0])

    info("*** Executando a CLI\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
```