// ====================================================
// HERO HERO IMAGE COLLECTOR
// ====================================================
// 1. Otvor Hero Hero a prihlás sa
// 2. Otvor Developer Tools (Cmd+Option+I)
// 3. Choď na tab "Console"
// 4. Skopíruj a vlož celý tento kód
// 5. Stlač Enter a počkaj (~10-15 minút)
// 6. Automaticky sa stiahne JSON súbor
// ====================================================

(async function() {
  const POST_IDS = [
    "davidkajuchxnxhhmfwmbafbpzpyzmolbdq",
    "davidkajuchxnxhhmfwkmgpvmmzlpbbjgfxa",
    "davidkajuchxnxhhmfwulsrdzxuwkpfwdbkrg",
    "davidkajuchxnxhhmfwierydayttyvubkutgq",
    "davidkajuchxnxhhmfwgwfmwialjzwrxhgenw",
    "davidkajuchxnxhhmfwdsvsnmolysihuwcg",
    "davidkajuchxnxhhmfwcdajtarluydagwktzw",
    "davidkajuchxnxhhmfwtrcrmtlqrxxgtrrfq",
    "davidkajuchxnxhhmfwcvsgiscqqivkhpw",
    "davidkajuchxnxhhmfwwyuipjdwievvsyayg",
    "davidkajuchxnxhhmfwwmjmlsllksajg",
    "davidkajuchxnxhhmfwocismcpvasvsuiejw",
    "davidkajuchxnxhhmfwbavvsryxerkpnekhjxzq",
    "davidkajuchxnxhhmfwlaapolsbwqecahziycw",
    "davidkajuchxnxhhmfwwzaywooznxxltkuqrgiw",
    "davidkajuchxnxhhmfwhqpqjqqtzghtmvgea",
    "davidkajuchxnxhhmfwdiyqljqdbgliuqmqmlw",
    "davidkajuchxnxhhmfweadekmzxdcquqlcbjfa",
    "davidkajuchxnxhhmfwfkjuyjoaeizfullfjjw",
    "davidkajuchxnxhhmfwwchpzzlmrbupskyfw",
    "davidkajuchxnxhhmfwvpbzixsbraoenrika",
    "davidkajuchxnxhhmfwueopaufcuwaywbwajg",
    "davidkajuchxnxhhmfwcmsljvmxkxcomolyufa",
    "davidkajuchxnxhhmfwmtabhruhrsygwfjag",
    "davidkajuchxnxhhmfwcausltxmsyxvbiifeuq",
    "davidkajuchxnxhhmfwjwmurhtirfvguaykzq",
    "davidkajuchxnxhhmfwdijppliwfztcuoruyslqda",
    "davidkajuchxnxhhmfwtwzdfrfjnflxnovimia",
    "davidkajuchxnxhhmfwwudevkemszfthdcefa",
    "davidkajuchxnxhhmfwbstibedxduxchquytq",
    "davidkajuchxnxhhmfwqqhixsrcmliyhfwkirgg",
    "davidkajuchxnxhhmfwatrgfwukgilcyshosq",
    "davidkajuchxnxhhmfwmwwhrakjpsdmqwfig",
    "davidkajuchxnxhhmfwwvgcpktommqnwvdevwvpw",
    "davidkajuchxnxhhmfwejorunclkhxojhvyiffw",
    "davidkajuchxnxhhmfwvzrxddfhgtcfzgdtzhw",
    "davidkajuchxnxhhmfwfeslicxygyshhflrhlog",
    "davidkajuchxnxhhmfwykgtekbotyrfgnqq",
    "davidkajuchxnxhhmfwrrqzamaiciekzgyw",
    "davidkajuchxnxhhmfwpktxrahexoidrjg",
    "davidkajuchxnxhhmfwwxlujyacdtqvqeppq",
    "davidkajuchxnxhhmfwzyxvosuzqtxmnzvq",
    "davidkajuchxnxhhmfwexezriruznoyvnxbmvaq",
    "davidkajuchxnxhhmfwewbraqgqdvbsnhqgcw",
    "davidkajuchxnxhhmfwyjirltyqbnrybduhtg",
    "davidkajuchxnxhhmfwxkjtgooarkzqgzxpiizg",
    "davidkajuchxnxhhmfwrhzopicylfdlbpyzqzkw",
    "davidkajuchxnxhhmfwjwtbldhuobvbyoavkww",
    "davidkajuchxnxhhmfwddqndeoqqdimtevbloyw",
    "davidkajuchxnxhhmfwuibnxlctjdmvtwousdydaw",
    "davidkajuchxnxhhmfwzugwbuvtuqlnyng",
    "davidkajuchxnxhhmfwyubpvwaclxcxlpna",
    "davidkajuchxnxhhmfwwisfadfvpqvoqymivxhkq",
    "davidkajuchxnxhhmfwbutftvjfzacfpojhtw",
    "davidkajuchxnxhhmfwvumpdhmirqziixxiw",
    "davidkajuchxnxhhmfwtiyeixixvgqchsw",
    "davidkajuchxnxhhmfwmlkahngobisqlwjqtdfw",
    "davidkajuchxnxhhmfwwyctfmlzskzrigdvcvlcw",
    "davidkajuchxnxhhmfwybmcunywrxlqyhfebq",
    "davidkajuchxnxhhmfwdkuxkdwmfpwyg",
    "davidkajuchxnxhhmfwdikrgiptxxzvuisa",
    "davidkajuchxnxhhmfwnpuedeiodkgztxnjmvg",
    "davidkajuchxnxhhmfwjsrdqvjomfwbkwwnza",
    "davidkajuchxnxhhmfwavsvsfylnsbefapanhpw",
    "davidkajuchxnxhhmfwpolcghwnvconmexjxyjw",
    "davidkajuchxnxhhmfwlqmfmevtjducclbka",
    "davidkajuchxnxhhmfwrsqajregemnenvnujcuq",
    "davidkajuchxnxhhmfwicqabdghuiuulecw",
    "davidkajuchxnxhhmfwkrkifsaunhlxwtxxmq",
    "davidkajuchxnxhhmfwamvzxvhgltgkcgkdyq",
    "davidkajuchxnxhhmfwydtrdhkniyiiovhwg",
    "davidkajuchxnxhhmfwgvabgixblnyqggojymog",
    "davidkajuchxnxhhmfwnznynupnmymkgsqjhiw",
    "davidkajuchxnxhhmfwlevpetxvzlkhdcsa",
    "davidkajuchxnxhhmfwvhvpxsgtpokzbelmxla",
    "davidkajuchxnxhhmfwmseruigrfqbsihrqa",
    "davidkajuchxnxhhmfwugzewkxyrmmtoqmbzltq",
    "davidkajuchxnxhhmfwjafyghiztjpwltyqmtg",
    "davidkajuchxnxhhmfwfqveygzmpcfjtgdbtq",
    "davidkajuchxnxhhmfwgiaafthnaqyovklwsa",
    "davidkajuchxnxhhmfwttrpyorfpacdbq",
    "davidkajuchxnxhhmfwbgxvumjnjavavbwgqa",
    "davidkajuchxnxhhmfwlfzyuvrdkacajtzmmzw",
    "davidkajuchxnxhhmfwvkxiqskievodbwelq",
    "davidkajuchxnxhhmfwbetfgnelmdmytuqskq",
    "davidkajuchxnxhhmfwdbfdomzliggrxncnlq",
    "davidkajuchxnxhhmfwjoqrmgvaprwksdxhzzvq",
    "davidkajuchxnxhhmfwpbrteguafsdkrcpxjaq",
    "davidkajuchxnxhhmfwmroagqjvkswfzfahetg",
    "davidkajuchxnxhhmfwowvrdsektgysbjyw",
    "davidkajuchxnxhhmfwyvevkentrglzumeyzq",
    "davidkajuchxnxhhmfwhicfcuoogkvdzg",
    "davidkajuchxnxhhmfwpxvmjxnemxwqyrxw",
    "davidkajuchxnxhhmfwiuzxuniupamkjyoftkrzpq",
    "davidkajuchxnxhhmfwufqhisdizdlealrfw",
    "davidkajuchxnxhhmfwskxmewgzybfwdsjvwa",
    "davidkajuchxnxhhmfwqpupgtvrtbujtq",
    "davidkajuchxnxhhmfwzufjprnswuxzlgefnxw",
    "davidkajuchxnxhhmfwotqalincfcyhduzq",
    "davidkajuchxnxhhmfwzjiitwqmfmhukogouag",
    "davidkajuchxnxhhmfwjxjlcyneetwbepelwig",
    "davidkajuchxnxhhmfwcwwkgafvjdnptuwlznw",
    "davidkajuchxnxhhmfwbyaqtqlpavfghgema",
    "davidkajuchxnxhhmfwwygosihjuabcrwshdg",
    "davidkajuchxnxhhmfwhhrspxkkgxdoqw",
    "davidkajuchxnxhhmfwtyxmbwwfvfyabdija",
    "davidkajuchxnxhhmfwoalldkrhagsgytewmpw",
    "davidkajuchxnxhhmfwuiczgcldkijwxgagw",
    "davidkajuchxnxhhmfwlblrvvqgwsceymhfuw",
    "davidkajuchxnxhhmfwtdhrjfzneqhrpvww",
    "davidkajuchxnxhhmfwwdlmilcjufllyrknuulw",
    "davidkajuchxnxhhmfwibdifbjbftqiqrfwzw",
    "davidkajuchxnxhhmfwrjcazriyacnauaxruw",
    "davidkajuchxnxhhmfwvqowisweqnqmeywjgkq",
    "davidkajuchxnxhhmfwasmxezurlvmxmzibcq",
    "davidkajuchxnxhhmfwrtqqpdaufpocgpzxw",
    "davidkajuchxnxhhmfwtrrjsxbizwggaprzq",
    "davidkajuchxnxhhmfwobfkqzvoatjexitq",
    "davidkajuchxnxhhmfwblxuqobfqhltvzorbzta",
    "davidkajuchxnxhhmfwixotwqwtkekireujga",
    "davidkajuchxnxhhmfwlsypmqjdgjkopvqhyica",
    "davidkajuchxnxhhmfwwhowuznwxukemqupmpq",
    "davidkajuchxnxhhmfwvetrkbpllagzbmkw",
    "davidkajuchxnxhhmfwcizsdjxnporbqfduyzw",
    "davidkajuchxnxhhmfwntrxwukeagyiruendfsa",
    "davidkajuchxnxhhmfwpinnayeaveefaera",
    "davidkajuchxnxhhmfwtnrwnrdcaxanjhixddag",
    "davidkajuchxnxhhmfwhxcarbnrkdkdsfgqa",
    "davidkajuchxnxhhmfwligpwxtodavotztvg",
    "davidkajuchxnxhhmfwbgvvnuqxjqjwftcpmw",
    "davidkajuchxnxhhmfwojyogqxvuztrceksq",
    "davidkajuchxnxhhmfwcdfwslnfljgtwwgbzoq",
    "davidkajuchxnxhhmfwdctyaxxhqhnquqzq",
    "davidkajuchxnxhhmfwynrxqlfbdpjcrlw",
    "davidkajuchxnxhhmfwyylngyhnxoogrzjptng",
    "davidkajuchxnxhhmfwvbqislpnfxgkduohka",
    "davidkajuchxnxhhmfwujxacudysntnjhqmjigq",
    "davidkajuchxnxhhmfwybcdgltijovcwqquqa",
    "davidkajuchxnxhhmfwulxiffyhmrksrzw",
    "davidkajuchxnxhhmfwhowiomugeephcrpctlpvtw",
    "davidkajuchxnxhhmfwykkxoycdbzcgcclba",
    "davidkajuchxnxhhmfwjnppeoyxddryvvnstw",
    "davidkajuchxnxhhmfwzlfdsbvzqandnvqttmw",
    "davidkajuchxnxhhmfwbuwdcggxslmddclmpsg",
    "davidkajuchxnxhhmfwhsiegzaoqwjgwarriig",
    "davidkajuchxnxhhmfwnsmebywwjqlqnfjknq",
    "davidkajuchxnxhhmfwdlvurumemzvtdczurq",
    "davidkajuchxnxhhmfwewhduktkgtigcwbea",
    "davidkajuchxnxhhmfwfjjdynbgvsdfedpocw",
    "davidkajuchxnxhhmfwgnqqjizdebyiltyumzbcsa",
    "davidkajuchxnxhhmfwyzjvgflnztdxq",
    "davidkajuchxnxhhmfwhufazuudljshmnfw",
    "davidkajuchxnxhhmfwzrmafcfvzhtfquaxzua",
    "davidkajuchxnxhhmfwidbfatwagvjlqmanw",
    "davidkajuchxnxhhmfwndgaohotcmsbsgdcw",
    "davidkajuchxnxhhmfwvlhldbqxxbdvobqba",
    "davidkajuchxnxhhmfwajxqpfjbvoarnfsrbzlig",
    "davidkajuchxnxhhmfwncfdnzefdyuikzbq",
    "davidkajuchxnxhhmfwjlkkoiidrjnnvbegfkaq",
    "davidkajuchxnxhhmfwqoduzbexfyibueowzieq",
    "davidkajuchxnxhhmfwanpcpjkvgseqbrsewa",
    "davidkajuchxnxhhmfwgeksuktfgrilcdcicxw",
    "davidkajuchxnxhhmfwrmyxlwpraraocozeqa",
    "davidkajuchxnxhhmfwntvwmaterjriznvyxgw",
    "davidkajuchxnxhhmfwwuqghqhptuamdokvfgg",
    "davidkajuchxnxhhmfwdsplzubqjyqygerora",
    "davidkajuchxnxhhmfwogxjotagpksxmeg",
    "davidkajuchxnxhhmfwodnrirsdxlimkvbtrsyg",
    "davidkajuchxnxhhmfwfhvtizvtdbypnwrbnsq",
    "davidkajuchxnxhhmfwelgdkkadfykekxg",
    "davidkajuchxnxhhmfwrxioltsryxnqqjsow",
    "davidkajuchxnxhhmfwcpjpycrztlxva",
    "davidkajuchxnxhhmfwgkvvzmmsddcuskxca",
    "davidkajuchxnxhhmfwbsfmxeizgewkuyhpugsw",
    "davidkajuchxnxhhmfwnlsiydwfqhtuexgupg",
    "davidkajuchxnxhhmfwexuyqomwfpllvupcg",
    "davidkajuchxnxhhmfwmpmucywbdwepwgfeq",
    "davidkajuchxnxhhmfwzxlujwinzygexopw",
    "davidkajuchxnxhhmfwconexxomympcpxfkrxwela",
    "davidkajuchxnxhhmfwevhdkrorafhniaolstg",
    "davidkajuchxnxhhmfwjhhgauoknlsysbuda",
    "davidkajuchxnxhhmfwipvsnsvimmyexfrcw",
    "davidkajuchxnxhhmfwujbxdxhtvxtjotzcxg",
    "davidkajuchxnxhhmfwssovzmzslyiiefluvfta",
    "davidkajuchxnxhhmfwsneskfejnbsmyiog",
    "davidkajuchxnxhhmfwegabfvocgdqkfwyvpzg",
    "davidkajuchxnxhhmfwzkwltqnbjhossdojew",
    "davidkajuchxnxhhmfwthroyqkzqbxlscgbqvxq",
    "davidkajuchxnxhhmfwnnfaeynypihkdqqjldq",
    "davidkajuchxnxhhmfwurxiswzyijlxcbngvq"
  ];

  console.log(`🚀 Starting collection of ${POST_IDS.length} posts...`);
  console.log('This will take about 10-15 minutes. Please wait...');

  const results = [];
  const total = POST_IDS.length;

  for (let i = 0; i < total; i++) {
    const postId = POST_IDS[i];
    const url = `https://herohero.co/davidkajuch/post/${postId}`;

    console.log(`[${i+1}/${total}] Processing ${postId.substring(0, 20)}...`);

    try {
      // Fetch the page
      const response = await fetch(url);
      const html = await response.text();

      // Parse with DOMParser
      const parser = new DOMParser();
      const doc = parser.parseFromString(html, 'text/html');

      // This won't work for client-rendered content, so we navigate instead
      // Navigate to the page
      const currentUrl = window.location.href;

      // Use history API to avoid full reload
      window.location.href = url;
      await new Promise(r => setTimeout(r, 3000));

      // Now collect images from current page
      const imgs = document.querySelectorAll('img[src*="assets.herohero.co/prod/images/post/davidkajuch"]');
      const images = [...new Set(Array.from(imgs).map(img => img.src))];

      const titleEl = document.querySelector('h4');
      const title = titleEl ? titleEl.innerText.trim() : '';

      results.push({
        id: postId,
        url: url,
        title: title,
        images: images,
        imageCount: images.length
      });

      console.log(`   ✓ Found ${images.length} images`);

    } catch (e) {
      console.error(`   ✗ Error: ${e.message}`);
      results.push({
        id: postId,
        url: url,
        error: e.message,
        images: []
      });
    }
  }

  // Download results
  const data = { posts: results, collected_at: new Date().toISOString() };
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'collected_data.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);

  const totalImages = results.reduce((sum, p) => sum + (p.imageCount || 0), 0);
  console.log(`\n✅ DONE!`);
  console.log(`📊 Collected ${totalImages} images from ${results.length} posts`);
  console.log(`📁 File downloaded as: collected_data.json`);
  console.log(`\nNext steps:`);
  console.log(`1. Move collected_data.json to /Users/ksti/herohero_scraper/`);
  console.log(`2. Run: python3 full_pipeline.py --download`);

  return { totalPosts: results.length, totalImages };
})();
