# EduWallet v3 — Multi-school School Wallet

Flask + SQLite. Parents deposit via MTN Rwanda / Airtel Rwanda, students request withdrawals, the school patron approves, school admins manage users, and the **platform superadmin** manages schools.

## Run

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Open http://127.0.0.1:5000  
Pages load Tailwind, Chart.js and Google Fonts from CDN (internet required in the browser).

### First logins

| Who | School | Username | Password |
|-----|--------|----------|----------|
| **Platform owner (you)** | *(none)* | `superadmin` | `super123` |
| Demo school admin | Kigali Demo Secondary School | `admin` | `admin123` |
| Demo school patron | same | `patron` | `patron123` |

School admin/patron must change password on first login. Then use **Admin → Import list** with `sample_import.csv`.

On the login page, **search and select the school** before entering username/password (prevents cross-school login errors). Superadmin leaves the school field empty.

---

## All 19 improvement points

| # | Feature |
|---|---------|
| 1, 11 | Tailwind UI, animated responsive navbar |
| 2, 6 | Bulk import creates student + parent together; parent phone linked |
| 3 | Username = full name; password = Firstname123; forced change |
| 4 | Structured schema (schools, users, students, wallets, tx, notifications, otp, sms_log, audit) |
| 5 | Parent picks MTN or Airtel on deposit |
| 7 | Admin KPIs, charts, insights, backup (.db / CSV zip / server) |
| 8 | OTP: email (students) / SMS (parents); optional 2FA in Security |
| 9 | 5% service fee on deposits (editable); student receives net |
| 10 | Patron weekly summary, top students/parents |
| 12 | Landing + mission + contact + matching footer |
| 13 | Centered green-tick success pop-ups |
| 14 | Parent sees request while online; student notified when parent views it |
| **15** | **Page loader**: connection quality 1–5, 3 animated dots, blurred screen, 3–5 s |
| **16** | **External depositors**: patron links a phone to a student; that number can fund the wallet |
| **17** | **Request alerts**: in-app notification + SMS to parent MTN/Airtel number |
| **18** | **Multi-school login**: search box for school before credentials |
| **19** | **Superadmin** creates schools + school admin & patron with temp passwords |

---

## Production notes

* Payments are **simulated** until you wire `services.py` → `LiveGateway` (MTN MoMo / Airtel Money).
* OTP delivery: configure SMTP for email and Africa's Talking for SMS. Console delivery is development-only; in production, missing providers fail closed and OTPs are never displayed in the UI.
* Set `EDUWALLET_ENV=production`, a long random `EDUWALLET_SECRET`, `EDUWALLET_HTTPS=1`, and serve behind a production WSGI server.
* Password recovery is available from the login page and requires an OTP sent to the account's previously verified email address or phone number. School admins cannot reset superadmin accounts or accounts belonging to another school.


## Africa's Talking SMS sandbox (local Windows testing)

This build supports Africa's Talking **sandbox and production SMS**. Sandbox sends do not reach real handsets; use the Africa's Talking simulator and its inbox/session logs. The sandbox username is always `sandbox`. For live sending, set `EDUWALLET_AT_ENV=production` and use the approved live application username and API key. Generate a fresh API key from the Sandbox application's Settings → API Key. Do not reuse a key that has been exposed in chat, and never commit `.env` to GitHub.

1. Copy `.env.example` to `.env` in this folder.
2. Put your newly generated **sandbox** API key in `EDUWALLET_AT_API_KEY`. Keep the other sandbox settings as shown.
3. In PowerShell, from this folder run:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   py -m pip install -r requirements.txt
   ```

4. Send a one-off test message to a phone number registered/open in the Africa's Talking simulator:

   ```powershell
   py test_sms.py 0788123456
   ```

   Replace the example number with the simulator phone number you are using. You can also use `+2507XXXXXXXX`.
5. Check the simulator inbox and the terminal output.
6. Start EduWallet:

   ```powershell
   py app.py
   ```

   Open `http://127.0.0.1:5000`. Parent SMS OTPs and withdrawal-request alerts use the configured sandbox provider. `EDUWALLET_DEV_SHOW_OTP=1` displays OTP codes only in development for troubleshooting. It is forcibly disabled when `EDUWALLET_ENV=production`.

If Windows PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

**Important:** Mobile-money deposits/withdrawals remain simulated; Africa's Talking SMS does not connect MTN MoMo or Airtel Money payments. Do not use this demo database for real funds or production records.
