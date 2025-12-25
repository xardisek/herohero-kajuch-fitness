#!/usr/bin/env python3
"""
Hero Hero Image Collector - Uses Playwright to collect all image URLs from posts
Run this after logging in manually in the browser.
"""

import asyncio
import json
import re
from pathlib import Path
from playwright.async_api import async_playwright

OUTPUT_DIR = Path(__file__).parent
DATA_FILE = OUTPUT_DIR / "collected_data.json"

# All post URLs collected from Hero Hero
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


async def collect_from_existing_browser():
    """Connect to existing Chrome session and collect images"""
    async with async_playwright() as p:
        # Connect to existing Chrome - you need to start Chrome with remote debugging:
        # /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222
        try:
            browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        except Exception as e:
            print(f"Could not connect to existing Chrome. Error: {e}")
            print("\nTo use existing session, start Chrome with:")
            print('  /Applications/Google\\ Chrome.app/Contents/MacOS/Google\\ Chrome --remote-debugging-port=9222')
            print("\nOr run with --new-browser flag to start a fresh browser (requires manual login)")
            return None

        context = browser.contexts[0]
        page = context.pages[0] if context.pages else await context.new_page()

        return await collect_images(page)


async def collect_with_new_browser():
    """Start new browser, login manually, then collect"""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        # Navigate to login
        await page.goto("https://herohero.co/davidkajuch")

        print("\n" + "="*60)
        print("Please login manually in the browser window.")
        print("Once logged in and you see the posts, press Enter here...")
        print("="*60)
        input()

        result = await collect_images(page)

        await browser.close()
        return result


async def collect_images(page):
    """Collect all image URLs from posts"""
    results = []
    total = len(POST_URLS)

    for idx, url in enumerate(POST_URLS):
        print(f"[{idx+1}/{total}] Processing: {url.split('/')[-1][:20]}...")

        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            await page.wait_for_timeout(1000)  # Extra wait for images

            # Get title
            title_el = await page.query_selector("h4")
            title = await title_el.inner_text() if title_el else ""

            # Get all post images (not profile pics)
            images = await page.evaluate("""
                () => {
                    const imgs = document.querySelectorAll('img[src*="assets.herohero.co/prod/images/post"]');
                    return Array.from(imgs).map(img => img.src);
                }
            """)

            # Remove duplicates and clean URLs
            unique_images = list(dict.fromkeys(images))

            post_id = url.split('/')[-1]
            results.append({
                "id": post_id,
                "url": url,
                "title": title.strip(),
                "images": unique_images,
                "imageCount": len(unique_images)
            })

            print(f"    Found {len(unique_images)} images")

        except Exception as e:
            print(f"    ERROR: {e}")
            results.append({
                "url": url,
                "error": str(e),
                "images": []
            })

    # Save results
    data = {"posts": results}
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    total_images = sum(p.get("imageCount", 0) for p in results)
    print(f"\n{'='*60}")
    print(f"DONE! Collected {total_images} images from {len(results)} posts")
    print(f"Data saved to: {DATA_FILE}")
    print(f"{'='*60}")

    return data


async def main():
    import sys

    if "--new-browser" in sys.argv:
        await collect_with_new_browser()
    else:
        result = await collect_from_existing_browser()
        if result is None:
            print("\nTrying with new browser...")
            await collect_with_new_browser()


if __name__ == "__main__":
    asyncio.run(main())
