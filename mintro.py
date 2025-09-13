import requests
import random
import string
import json
import time
from bs4 import BeautifulSoup
from eth_account import Account

Account.enable_unaudited_hdwallet_features()

class TempMail5:
    def __init__(self):
        self.base_url = "https://generator.email/"
        self.email = None
        self.session = requests.Session()
        self.session.headers.update({
            "Host": "generator.email",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
        })

    def get_new_email(self):
        r = self.session.get(self.base_url)
        soup = BeautifulSoup(r.text, "html.parser")
        span = soup.find("span", {"id": "email_ch_text"})
        if span:
            self.email = span.text.strip()
        return self.email

URL = "https://mintro.ai/api/waitlist"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "Accept": "*/*",
    "Origin": "https://mintro.ai",
    "Referer": "https://mintro.ai/",
    "Content-Type": "application/json",
    "Accept-Language": "en-US,en;q=0.9,id;q=0.8",
}

def random_twitter():
    return "@user" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))

def generate_wallet():
    acct = Account.create()
    return acct.address, acct.key.hex()

def main():
    jumlah = int(input("Masukkan jumlah akun: "))
    reff = input("Masukkan referral code: ")

    mailer = TempMail5()

    with open("mintro.txt", "a") as f:
        for i in range(1, jumlah+1):
            email = mailer.get_new_email()
            address, pk = generate_wallet()
            twitter = random_twitter()

            payload = {
                "email": email,
                "walletAddress": address,
                "twitterUsername": twitter,
                "referralCode": reff
            }

            try:
                r = requests.post(URL, headers=HEADERS, data=json.dumps(payload))
                if r.status_code == 200:
                    print(f"[{i}/{jumlah}] ✅ sukses: {email} | {address}")
                    f.write(f"{address} | {pk} | {email} | {twitter}\n")
                elif r.status_code == 429:
                    data = r.json()
                    retry_after = data.get("retryAfter", 30)
                    print(f"[{i}/{jumlah}] ⏳ rate limit, tunggu {retry_after}s...")
                    time.sleep(retry_after + 5)  # extra buffer
                    continue  # coba lagi di loop berikutnya
                else:
                    print(f"[{i}/{jumlah}] ❌ gagal {r.status_code}: {r.text}")
            except Exception as e:
                print(f"[{i}/{jumlah}] ⚠️ error: {e}")

            # delay acak biar aman
            time.sleep(random.randint(15, 30))

if __name__ == "__main__":
    main()
