import time
import pywhatkit


def send_whatsapp_message():
    phone_number = ("+916383419415" )
    # <-- replace with real number (include country code)
    message = "🚨 SOS! I need help immediately!"
    hour = time.localtime().tm_hour
    minute = time.localtime().tm_min + 1  # send 1 minute later to avoid timing issues

    pywhatkit.sendwhatmsg(phone_number, message, hour, minute)
    print("\nSOS Message scheduled on WhatsApp!")


def main():
    print("=== Simple SOS WhatsApp App ===")
    print("Press ENTER 3 times quickly to send SOS.")

    tap_times = []

    while True:
        input()  # Wait for Enter key
        now = time.time()
        tap_times.append(now)

        if len(tap_times) > 3:
            tap_times.pop(0)

        if len(tap_times) == 3 and (tap_times[2] - tap_times[0] < 3):
            send_whatsapp_message()
            tap_times.clear()


if __name__ == "__main__":
    main()
