my_servers={
    "webserver":"192.168.11.121",
    "dbserver":"123.13.212.89",
    "payserver":"34.124.134.25",
    "customerserver":"135.11.123.24"
}
print("Server list:")
print("Server Name".ljust(15),"IP Address")
print("-"*30)
for name,ip in my_servers.items():
    print(name.ljust(15), ip)
my_servers.update({"productserver":"34.56.78.93"})
print("\n updated server List:")
print("serverName".ljust(15),"IP Address")
print("-" * 30)
for name,ip in my_servers.items():
    print(name.ljust(15),ip)
obj1=my_servers.get("payserver")
print("\n Payserver IP Address:",obj1)