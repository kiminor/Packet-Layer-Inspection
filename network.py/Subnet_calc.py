import ipaddress
user_input=input("Enter any IP/CIDR:")
network = ipaddress.ip_network(user_input, strict=False)
print(network)
print("Network address:", network.network_address)
print("Broadcast address:", network.broadcast_address)
print("Total addresses:", network.num_addresses)
print("usable addresses:\n")
for i in network.hosts():
    print(" ",i)
