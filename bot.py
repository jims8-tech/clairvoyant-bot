def handle_message(message):
    if message.startswith(".ping"):
        return "Pong!"

    if message.startswith(".menu"):
        return """
╔═══ CLAIRVOYANT ═══╗
.ping
.menu
.about
╚═══════════════════╝
"""

    if message.startswith(".about"):
        return "Clairvoyant WhatsApp Bot"

    return None


while True:
    msg = input("Message: ")

    response = handle_message(msg)

    if response:
        print(response)
