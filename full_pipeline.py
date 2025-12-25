#!/usr/bin/env python3
"""
Hero Hero Full Pipeline
Connects to existing Chrome, collects images, downloads, and runs OCR.

Usage:
1. Start Chrome with:
   /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222

2. Login to Hero Hero manually

3. Run this script:
   python full_pipeline.py
"""

import asyncio
import json
import os
import base64
import requests
from pathlib import Path
from datetime import datetime

# Try to import playwright
try:
    from playwright.async_api import async_playwright
    HAS_PLAYWRIGHT = True
except ImportError:
    HAS_PLAYWRIGHT = False
    print("Playwright not installed. Run: pip install playwright && playwright install chromium")

# Try to import openai for OCR
try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

# Configuration
BASE_DIR = Path(__file__).parent
IMAGES_DIR = BASE_DIR / "images"
OUTPUT_DIR = BASE_DIR / "output"
DATA_FILE = BASE_DIR / "collected_data.json"

# All 190 post URLs
POST_URLS = [
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwmbafbpzpyzmolbdq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwkmgpvmmzlpbbjgfxa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwulsrdzxuwkpfwdbkrg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwierydayttyvubkutgq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwgwfmwialjzwrxhgenw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdsvsnmolysihuwcg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcdajtarluydagwktzw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwtrcrmtlqrxxgtrrfq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcvsgiscqqivkhpw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwyuipjdwievvsyayg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwmjmlsllksajg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwocismcpvasvsuiejw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbavvsryxerkpnekhjxzq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwlaapolsbwqecahziycw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwzaywooznxxltkuqrgiw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwhqpqjqqtzghtmvgea",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdiyqljqdbgliuqmqmlw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfweadekmzxdcquqlcbjfa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwfkjuyjoaeizfullfjjw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwchpzzlmrbupskyfw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvpbzixsbraoenrika",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwueopaufcuwaywbwajg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcmsljvmxkxcomolyufa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwmtabhruhrsygwfjag",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcausltxmsyxvbiifeuq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjwmurhtirfvguaykzq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdijppliwfztcuoruyslqda",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwtwzdfrfjnflxnovimia",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwudevkemszfthdcefa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbstibedxduxchquytq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwqqhixsrcmliyhfwkirgg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwatrgfwukgilcyshosq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwmwwhrakjpsdmqwfig",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwvgcpktommqnwvdevwvpw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwejorunclkhxojhvyiffw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvzrxddfhgtcfzgdtzhw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwfeslicxygyshhflrhlog",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwykgtekbotyrfgnqq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwrrqzamaiciekzgyw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwpktxrahexoidrjg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwxlujyacdtqvqeppq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzyxvosuzqtxmnzvq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwexezriruznoyvnxbmvaq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwewbraqgqdvbsnhqgcw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwyjirltyqbnrybduhtg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwxkjtgooarkzqgzxpiizg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwrhzopicylfdlbpyzqzkw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjwtbldhuobvbyoavkww",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwddqndeoqqdimtevbloyw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwuibnxlctjdmvtwousdydaw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzugwbuvtuqlnyng",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwyubpvwaclxcxlpna",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwisfadfvpqvoqymivxhkq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbutftvjfzacfpojhtw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvumpdhmirqziixxiw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwtiyeixixvgqchsw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwmlkahngobisqlwjqtdfw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwyctfmlzskzrigdvcvlcw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwybmcunywrxlqyhfebq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdkuxkdwmfpwyg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdikrgiptxxzvuisa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwnpuedeiodkgztxnjmvg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjsrdqvjomfwbkwwnza",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwavsvsfylnsbefapanhpw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwpolcghwnvconmexjxyjw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwlqmfmevtjducclbka",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwrsqajregemnenvnujcuq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwicqabdghuiuulecw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwkrkifsaunhlxwtxxmq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwamvzxvhgltgkcgkdyq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwydtrdhkniyiiovhwg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwgvabgixblnyqggojymog",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwnznynupnmymkgsqjhiw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwlevpetxvzlkhdcsa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvhvpxsgtpokzbelmxla",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwmseruigrfqbsihrqa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwugzewkxyrmmtoqmbzltq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjafyghiztjpwltyqmtg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwfqveygzmpcfjtgdbtq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwgiaafthnaqyovklwsa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwttrpyorfpacdbq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbgxvumjnjavavbwgqa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwlfzyuvrdkacajtzmmzw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvkxiqskievodbwelq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbetfgnelmdmytuqskq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdbfdomzliggrxncnlq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjoqrmgvaprwksdxhzzvq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwpbrteguafsdkrcpxjaq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwmroagqjvkswfzfahetg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwowvrdsektgysbjyw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwyvevkentrglzumeyzq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwhicfcuoogkvdzg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwpxvmjxnemxwqyrxw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwiuzxuniupamkjyoftkrzpq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwufqhisdizdlealrfw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwskxmewgzybfwdsjvwa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwqpupgtvrtbujtq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzufjprnswuxzlgefnxw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwotqalincfcyhduzq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzjiitwqmfmhukogouag",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjxjlcyneetwbepelwig",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcwwkgafvjdnptuwlznw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbyaqtqlpavfghgema",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwygosihjuabcrwshdg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwhhrspxkkgxdoqw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwtyxmbwwfvfyabdija",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwoalldkrhagsgytewmpw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwuiczgcldkijwxgagw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwlblrvvqgwsceymhfuw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwtdhrjfzneqhrpvww",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwdlmilcjufllyrknuulw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwibdifbjbftqiqrfwzw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwrjcazriyacnauaxruw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvqowisweqnqmeywjgkq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwasmxezurlvmxmzibcq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwrtqqpdaufpocgpzxw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwtrrjsxbizwggaprzq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwobfkqzvoatjexitq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwblxuqobfqhltvzorbzta",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwixotwqwtkekireujga",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwlsypmqjdgjkopvqhyica",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwhowuznwxukemqupmpq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvetrkbpllagzbmkw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcizsdjxnporbqfduyzw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwntrxwukeagyiruendfsa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwpinnayeaveefaera",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwtnrwnrdcaxanjhixddag",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwhxcarbnrkdkdsfgqa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwligpwxtodavotztvg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbgvvnuqxjqjwftcpmw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwojyogqxvuztrceksq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcdfwslnfljgtwwgbzoq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdctyaxxhqhnquqzq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwynrxqlfbdpjcrlw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwyylngyhnxoogrzjptng",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvbqislpnfxgkduohka",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwujxacudysntnjhqmjigq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwybcdgltijovcwqquqa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwulxiffyhmrksrzw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwhowiomugeephcrpctlpvtw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwykkxoycdbzcgcclba",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjnppeoyxddryvvnstw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzlfdsbvzqandnvqttmw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbuwdcggxslmddclmpsg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwhsiegzaoqwjgwarriig",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwnsmebywwjqlqnfjknq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdlvurumemzvtdczurq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwewhduktkgtigcwbea",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwfjjdynbgvsdfedpocw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwgnqqjizdebyiltyumzbcsa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwyzjvgflnztdxq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwhufazuudljshmnfw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzrmafcfvzhtfquaxzua",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwidbfatwagvjlqmanw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwndgaohotcmsbsgdcw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwvlhldbqxxbdvobqba",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwajxqpfjbvoarnfsrbzlig",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwncfdnzefdyuikzbq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjlkkoiidrjnnvbegfkaq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwqoduzbexfyibueowzieq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwanpcpjkvgseqbrsewa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwgeksuktfgrilcdcicxw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwrmyxlwpraraocozeqa",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwntvwmaterjriznvyxgw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwuqghqhptuamdokvfgg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwdsplzubqjyqygerora",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwogxjotagpksxmeg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwodnrirsdxlimkvbtrsyg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwfhvtizvtdbypnwrbnsq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwelgdkkadfykekxg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwrxioltsryxnqqjsow",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwcpjpycrztlxva",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwgkvvzmmsddcuskxca",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwbsfmxeizgewkuyhpugsw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwnlsiydwfqhtuexgupg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwexuyqomwfpllvupcg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwmpmucywbdwepwgfeq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzxlujwinzygexopw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwconexxomympcpxfkrxwela",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwevhdkrorafhniaolstg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwjhhgauoknlsysbuda",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwipvsnsvimmyexfrcw",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwujbxdxhtvxtjotzcxg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwssovzmzslyiiefluvfta",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwsneskfejnbsmyiog",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwegabfvocgdqkfwyvpzg",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwzkwltqnbjhossdojew",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwthroyqkzqbxlscgbqvxq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwnnfaeynypihkdqqjldq",
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwurxiswzyijlxcbngvq",
]


async def collect_images(page, post_urls=None):
    """Collect image URLs from all posts"""
    if post_urls is None:
        post_urls = POST_URLS

    results = []
    total = len(post_urls)

    for idx, url in enumerate(post_urls):
        post_id = url.split('/')[-1]
        print(f"[{idx+1}/{total}] {post_id[:25]}...", end=" ", flush=True)

        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            await page.wait_for_timeout(1500)

            # Get title
            title = await page.evaluate("""
                () => {
                    const h4 = document.querySelector('h4');
                    return h4 ? h4.innerText.trim() : '';
                }
            """)

            # Get images (only from davidkajuch's posts, not comments)
            images = await page.evaluate("""
                () => {
                    const imgs = document.querySelectorAll('img[src*="assets.herohero.co/prod/images/post/davidkajuch"]');
                    return [...new Set(Array.from(imgs).map(img => img.src))];
                }
            """)

            results.append({
                "id": post_id,
                "url": url,
                "title": title,
                "images": images,
                "imageCount": len(images)
            })

            print(f"-> {len(images)} images")

        except Exception as e:
            print(f"ERROR: {e}")
            results.append({
                "id": post_id,
                "url": url,
                "error": str(e),
                "images": []
            })

    # Save results
    data = {"posts": results, "collected_at": datetime.now().isoformat()}
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    total_images = sum(p.get("imageCount", 0) for p in results)
    print(f"\n{'='*60}")
    print(f"Collected {total_images} images from {len(results)} posts")
    print(f"Saved to: {DATA_FILE}")

    return data


def download_images(data: dict):
    """Download all images from collected data"""
    IMAGES_DIR.mkdir(exist_ok=True)
    downloaded = []

    all_images = []
    for post in data.get("posts", []):
        for idx, img_url in enumerate(post.get("images", [])):
            all_images.append({
                "url": img_url,
                "post_id": post.get("id", "unknown"),
                "post_title": post.get("title", ""),
                "index": idx
            })

    total = len(all_images)
    print(f"\nDownloading {total} images...")

    for i, img in enumerate(all_images):
        # Create filename
        ext = "png" if ".png" in img["url"] else "jpeg"
        filename = f"{img['post_id'][:20]}_{img['index']:02d}.{ext}"
        filepath = IMAGES_DIR / filename

        if filepath.exists():
            print(f"[{i+1}/{total}] SKIP (exists): {filename}")
            downloaded.append({"filepath": str(filepath), **img})
            continue

        try:
            response = requests.get(img["url"], timeout=30)
            response.raise_for_status()
            filepath.write_bytes(response.content)
            print(f"[{i+1}/{total}] OK: {filename}")
            downloaded.append({"filepath": str(filepath), **img})
        except Exception as e:
            print(f"[{i+1}/{total}] ERROR: {filename} - {e}")

    # Save manifest
    OUTPUT_DIR.mkdir(exist_ok=True)
    with open(OUTPUT_DIR / "downloaded.json", "w") as f:
        json.dump(downloaded, f, indent=2, ensure_ascii=False)

    print(f"\nDownloaded {len(downloaded)} images to {IMAGES_DIR}")
    return downloaded


def run_ocr(downloaded: list, use_gpt4: bool = True):
    """Run OCR on downloaded images"""
    if use_gpt4 and not HAS_OPENAI:
        print("OpenAI not installed. Run: pip install openai")
        print("Or use --tesseract flag for local OCR")
        return []

    results = []
    client = OpenAI() if use_gpt4 else None
    total = len(downloaded)

    print(f"\nRunning OCR on {total} images...")

    for i, item in enumerate(downloaded):
        filepath = item["filepath"]
        filename = Path(filepath).name
        print(f"[{i+1}/{total}] OCR: {filename}", end=" ", flush=True)

        try:
            if use_gpt4:
                with open(filepath, "rb") as f:
                    image_data = base64.b64encode(f.read()).decode("utf-8")

                ext = Path(filepath).suffix.lower()
                media_type = "image/png" if ext == ".png" else "image/jpeg"

                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": "Extract ALL text from this image. Return ONLY the text content, preserving structure. The text is in Slovak about fitness/exercise."
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{media_type};base64,{image_data}"}
                            }
                        ]
                    }],
                    max_tokens=4096
                )
                text = response.choices[0].message.content
            else:
                # Tesseract fallback
                import pytesseract
                from PIL import Image
                text = pytesseract.image_to_string(Image.open(filepath), lang='slk+eng')

            results.append({**item, "text": text})
            print(f"-> {len(text)} chars")

        except Exception as e:
            print(f"ERROR: {e}")
            results.append({**item, "text": f"[OCR ERROR: {e}]"})

    # Save results
    with open(OUTPUT_DIR / "ocr_results.json", "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nOCR complete. Results saved to {OUTPUT_DIR / 'ocr_results.json'}")
    return results


def combine_to_text(results: list):
    """Combine OCR results into a single text file"""
    OUTPUT_DIR.mkdir(exist_ok=True)
    output_file = OUTPUT_DIR / "david_kajuch_knowledge_base.txt"

    # Group by post
    posts = {}
    for item in results:
        post_id = item.get("post_id", "unknown")
        if post_id not in posts:
            posts[post_id] = {
                "title": item.get("post_title", ""),
                "texts": []
            }
        posts[post_id]["texts"].append((item.get("index", 0), item.get("text", "")))

    # Sort texts within each post
    for post_id in posts:
        posts[post_id]["texts"].sort(key=lambda x: x[0])

    # Write file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("DAVID KAJUCH - SCIENCE-BASED FITNESS KNOWLEDGE BASE\n")
        f.write(f"Extracted from Hero Hero - {datetime.now().strftime('%Y-%m-%d')}\n")
        f.write("=" * 80 + "\n\n")

        for post_id, post_data in posts.items():
            f.write("\n" + "=" * 80 + "\n")
            title = post_data["title"] or post_id[:30]
            f.write(f"POST: {title}\n")
            f.write("=" * 80 + "\n\n")

            for idx, text in post_data["texts"]:
                f.write(f"--- Slide {idx + 1} ---\n")
                f.write(text + "\n\n")

    print(f"\nKnowledge base saved to: {output_file}")
    return str(output_file)


async def main():
    import sys

    # Parse args
    args = sys.argv[1:]
    do_collect = "--collect" in args or "--all" in args
    do_download = "--download" in args or "--all" in args
    do_ocr = "--ocr" in args or "--all" in args
    do_combine = "--combine" in args or "--all" in args
    use_tesseract = "--tesseract" in args
    limit = None
    for arg in args:
        if arg.startswith("--limit="):
            limit = int(arg.split("=")[1])

    if not any([do_collect, do_download, do_ocr, do_combine]):
        print("""
Hero Hero Scraper - Full Pipeline

Usage:
  python full_pipeline.py [options]

Options:
  --collect    Collect image URLs from posts (requires Chrome with CDP)
  --download   Download images from collected URLs
  --ocr        Run OCR on downloaded images
  --combine    Combine OCR results into text file
  --all        Run all steps
  --tesseract  Use Tesseract instead of GPT-4 for OCR
  --limit=N    Only process first N posts

Steps:
  1. Start Chrome: /Applications/Google\\ Chrome.app/Contents/MacOS/Google\\ Chrome --remote-debugging-port=9222
  2. Login to Hero Hero manually
  3. Run: python full_pipeline.py --all

Requirements:
  pip install playwright openai requests
  playwright install chromium
        """)
        return

    data = None
    downloaded = None
    results = None

    if do_collect:
        if not HAS_PLAYWRIGHT:
            print("Playwright required for collection. Install: pip install playwright && playwright install chromium")
            return

        print("Connecting to Chrome...")
        async with async_playwright() as p:
            try:
                browser = await p.chromium.connect_over_cdp("http://localhost:9222")
                context = browser.contexts[0]
                page = context.pages[0] if context.pages else await context.new_page()

                urls = POST_URLS[:limit] if limit else POST_URLS
                data = await collect_images(page, urls)

            except Exception as e:
                print(f"Could not connect to Chrome: {e}")
                print("\nStart Chrome with: /Applications/Google\\ Chrome.app/Contents/MacOS/Google\\ Chrome --remote-debugging-port=9222")
                return

    if do_download:
        if data is None and DATA_FILE.exists():
            with open(DATA_FILE) as f:
                data = json.load(f)

        if data:
            downloaded = download_images(data)
        else:
            print("No data to download. Run --collect first.")

    if do_ocr:
        if downloaded is None:
            manifest = OUTPUT_DIR / "downloaded.json"
            if manifest.exists():
                with open(manifest) as f:
                    downloaded = json.load(f)

        if downloaded:
            results = run_ocr(downloaded, use_gpt4=not use_tesseract)
        else:
            print("No images to OCR. Run --download first.")

    if do_combine:
        if results is None:
            results_file = OUTPUT_DIR / "ocr_results.json"
            if results_file.exists():
                with open(results_file) as f:
                    results = json.load(f)

        if results:
            combine_to_text(results)
        else:
            print("No OCR results. Run --ocr first.")


if __name__ == "__main__":
    asyncio.run(main())
