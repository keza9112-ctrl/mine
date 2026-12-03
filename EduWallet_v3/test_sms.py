"""Send a one-off Africa's Talking sandbox SMS for simulator testing."""
import argparse
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from services import _send_sms_via_provider

parser = argparse.ArgumentParser(description="Send a test SMS to the Africa's Talking simulator")
parser.add_argument("phone", help="Simulator phone number, e.g. 0788123456 or +250788123456")
parser.add_argument("--message", default="EduWallet test: Africa's Talking sandbox SMS is connected.")
args = parser.parse_args()

if os.environ.get("EDUWALLET_SMS_PROVIDER", "").lower() not in ("africas_talking", "africastalking"):
    raise SystemExit("Set EDUWALLET_SMS_PROVIDER=africas_talking in your .env file first.")

try:
    _send_sms_via_provider(args.phone, args.message)
    print("SMS request accepted by the Africa's Talking sandbox. Check the simulator/inbox.")
except Exception as exc:
    raise SystemExit(f"SMS test failed: {exc}")
