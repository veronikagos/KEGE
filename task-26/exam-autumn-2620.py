with open(r'./task-files/2620.txt') as file:
    k = int(file.readline())
    n = int(file.readline())
    time = [i.strip() for i in file]

list_clients = sorted([*map(int, client.split())] for client in time)

obsluzheno = 0
clients_in_window = []
for client in list_clients:
    if len(clients_in_window) < k:
        clients_in_window.append(client)
        obsluzheno += 1
    elif len(clients_in_window) == k:
        finisher = sorted(clients_in_window, key= lambda x: x[1])
        ochered = list_clients[list_clients.index(clients_in_window[-1]) + 1:]
        for maybe_client in ochered:
            if maybe_client[0] > finisher[0][1]:
                clients_in_window = finisher[1:] + [maybe_client]
                obsluzheno += 1
                break
print(obsluzheno)


# Попытка на половинку




# list_clients = []
# for client in time:
#     client = [*map(int, client.split())]
#     list_clients.append(client)
#
# list_clients = sorted(list_clients)