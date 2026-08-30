def pode_reservar(reservas,data,hora_inicio, hora_fim):

    if hora_inicio >= hora_fim: # Evita reserva inválida
        return False

    for reserva in reservas: # Laço

        if reserva["data"] != data: # reserva atual é diferente da nova reserva?
            continue

        if reserva["status"] != "APROVADA":
            continue # Próx. Reserva

        if (
            hora_inicio < reserva["hora_fim"] and hora_fim > reserva["hora_inicio"]): # Nova reserva antes ou depois da existente?

            return False

    return True