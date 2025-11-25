import os
import sys
from skebby_sdk import SkebbyClient, SkebbyAuthException
import datetime

def main():
    client = SkebbyClient(username="ibill", password="dbcdf309-4b66-4aef-8ad4-0edd420f5a84")

    status = client.user.get_status(get_money=True)
    print(f"SMS Credits: {status['sms']}")
    print(f"Balance: €{status['money']}")

    landing_pages = client.landing_pages.get_landing_pages()
    print(f"Landing pages: {landing_pages}")    

if __name__ == "__main__":
    main()
