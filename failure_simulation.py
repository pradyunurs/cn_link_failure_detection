from mininet.net import Mininet
from mininet.cli import CLI

net = Mininet()
net.start()

print("Simulating link failure...")
net.configLinkStatus('s1', 's2', 'down')

CLI(net)

net.stop()