from smartcard.System import readers
from smartcard.util import toHexString

def get_nfc_uid():
    try:
        r = readers()
        if not r:
            print("❌ Aucun lecteur détecté.")
            return None

        reader = r[0]
        connection = reader.createConnection()
        connection.connect()

        apdu = [0xFF, 0xCA, 0x00, 0x00, 0x00]
        response, sw1, sw2 = connection.transmit(apdu)

        if sw1 == 0x90 and sw2 == 0x00:
            uid = toHexString(response).replace(" ", "")  # Supprime les espaces pour un format propre
            return uid
        else:
            print(f"❌ Erreur: SW1={hex(sw1)}, SW2={hex(sw2)}")
            return None

    except Exception as e:
        print(f"❌ Erreur NFC: {e}")
        return None
