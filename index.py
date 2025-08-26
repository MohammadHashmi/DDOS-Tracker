from cloudflare import Cloudflare
from dotenv import load_dotenv
from os import getenv

token = load_dotenv(".env")

token = getenv("CLOUDFLARE_API_TOKEN")


'''client = Cloudflare(
    api_token=load_dotenv(".env")["CLOUDFLARE_API_TOKEN"],
)
response = client.radar.attacks.layer3.timeseries()
print(response.meta)'''