```python
#!/usr/bin/env python

'Um exemplo simples de uma rede com 2 sta e 1 ap'

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    "Cria a rede."
    net = Mininet_wifi()

    info("*** Criando os nós\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='192.168.0.1/24')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='192.168.0.2/24')
    ap1 = net.addAccessPoint('ap1', ssid='simpletopo', mode='g',
                             channel="1")
    c0 = net.addController('c0')

    info("*** Configurando os nós\n")
    net.configureNodes()

    info("*** Associando as estações\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    info("*** Executando a CLI\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
```