from src.reserva import pode_reservar

def test_p1_horario_invalido():
    reservas = []

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "14:00",
        "10:00"
    )

    assert resultado is False


def test_p2_sem_reservas():
    reservas = []

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "10:00",
        "12:00"
    )

    assert resultado is True


def test_p3_reserva_outra_data():
    reservas = [
        {
            "data": "2026-09-11",
            "hora_inicio": "09:00",
            "hora_fim": "11:00",
            "status": "APROVADA"
        }
    ]

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "10:00",
        "12:00"
    )

    assert resultado is True


def test_p4_reserva_nao_aprovada():
    reservas = [
        {
            "data": "2026-09-10",
            "hora_inicio": "09:00",
            "hora_fim": "11:00",
            "status": "CANCELADA"
        }
    ]

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "10:00",
        "12:00"
    )

    assert resultado is True


def test_p5_comeca_quando_anterior_termina():
    reservas = [
        {
            "data": "2026-09-10",
            "hora_inicio": "09:00",
            "hora_fim": "11:00",
            "status": "APROVADA"
        }
    ]

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "11:00",
        "12:00"
    )

    assert resultado is True


def test_p6_termina_quando_existente_comeca():
    reservas = [
        {
            "data": "2026-09-10",
            "hora_inicio": "09:00",
            "hora_fim": "11:00",
            "status": "APROVADA"
        }
    ]

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "08:00",
        "09:00"
    )

    assert resultado is True


def test_p7_conflito_de_horario():
    reservas = [
        {
            "data": "2026-09-10",
            "hora_inicio": "09:00",
            "hora_fim": "11:00",
            "status": "APROVADA"
        }
    ]

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "10:00",
        "12:00"
    )

    assert resultado is False

def test_multiplas_reservas_sem_conflito():
    reservas = [
        {
            "data": "2026-09-11",
            "hora_inicio": "09:00",
            "hora_fim": "11:00",
            "status": "APROVADA"
        },
        {
            "data": "2026-09-10",
            "hora_inicio": "08:00",
            "hora_fim": "09:00",
            "status": "APROVADA"
        },
        {
            "data": "2026-09-10",
            "hora_inicio": "13:00",
            "hora_fim": "14:00",
            "status": "APROVADA"
        }
    ]

    resultado = pode_reservar(
        reservas,
        "2026-09-10",
        "10:00",
        "12:00"
    )

    assert resultado is True    