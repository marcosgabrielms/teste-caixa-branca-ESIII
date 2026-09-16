def pode_reservar(reservas, data, hora_inicio, hora_fim):
    """
    Verifica se uma nova reserva pode ser realizada.

    Cada reserva deve conter as chaves:
    - data
    - status
    - hora_inicio
    - hora_fim

    Retorna False quando o intervalo informado é inválido ou quando
    existe conflito com uma reserva aprovada na mesma data.
    Caso contrário, retorna True.
    """

    if hora_inicio >= hora_fim:
        return False

    for reserva in reservas:
        if reserva["data"] != data:
            continue

        if reserva["status"] != "APROVADA":
            continue

        if (
            hora_inicio < reserva["hora_fim"]
            and hora_fim > reserva["hora_inicio"]
        ):
            return False

    return True
