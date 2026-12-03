"""Simulación local, sin conexión a SIGS ni escrituras reales."""
def ejecutar(usuario, herramienta, args, tickets):
    if herramienta != "consultar_ticket":
        return {"estado":"denegado"}
    if not isinstance(args, dict) or set(args) != {"id"} or type(args["id"]) is not int or args["id"] <= 0:
        return {"estado":"argumento_invalido"}
    ticket = tickets.get(args["id"])
    if not ticket or ticket["propietario"] != usuario:
        return {"estado":"denegado"}
    return {"estado":"ok","ticket":{"id":args["id"],"estado":ticket["estado"]}}
