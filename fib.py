print((sq := [1, 4], [sq := sq + [sq[-1] + sq[-2]] for _ in range(2, 20)][-1])[1])
