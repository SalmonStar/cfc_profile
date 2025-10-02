import geni.portal as portal
import geni.rspec.pg as pg

request = portal.Context().makeRequestRSpec()

num_nodes = 2
nodes = []

for i in range(num_nodes):
    node = request.RawPC("node-{}".format(i))
    node.disk_image = "urn:publicid:IDN+emulab.net+image+emulab-ops//UBUNTU22-64-STD"
    node.component_manager_id = "urn:publicid:IDN+utah.cloudlab.us+authority+cm"
    node.hardware_type = "c6525-100g"

    bs = node.Blockstore("bs-{}".format(i), "/mydata")
    bs.size = "512GB"
    iface = node.addInterface("interface-{}".format(i))
    nodes.append(iface)

link = request.Link("link-0")
for iface in nodes:
    link.addInterface(iface)

portal.context.printRequestRSpec()
