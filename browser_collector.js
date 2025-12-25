// Hero Hero Image Collector - Browser Console Script
// Paste this into your browser console while logged into Hero Hero

(async function collectAllPosts() {
  const POST_URLS = [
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
    "https://herohero.co/davidkajuch/post/davidkajuchxnxhhmfwwchpzzlmrbupskyfw"
    // ... first 20 for testing
  ];

  const results = [];
  const iframe = document.createElement('iframe');
  iframe.style.display = 'none';
  document.body.appendChild(iframe);

  console.log(`Starting collection of ${POST_URLS.length} posts...`);

  for (let i = 0; i < POST_URLS.length; i++) {
    const url = POST_URLS[i];
    console.log(`[${i+1}/${POST_URLS.length}] ${url.split('/').pop().substring(0, 20)}...`);

    try {
      // Navigate iframe to post
      iframe.src = url;
      await new Promise(resolve => {
        iframe.onload = resolve;
        setTimeout(resolve, 5000); // Timeout after 5s
      });

      // Wait for content to load
      await new Promise(r => setTimeout(r, 2000));

      // Extract data from iframe
      const doc = iframe.contentDocument;
      const imgs = doc.querySelectorAll('img[src*="assets.herohero.co/prod/images/post/davidkajuch"]');
      const images = [...new Set(Array.from(imgs).map(img => img.src))];

      const titleEl = doc.querySelector('h4');
      const title = titleEl ? titleEl.innerText.trim() : '';

      results.push({
        id: url.split('/').pop(),
        url: url,
        title: title,
        images: images,
        imageCount: images.length
      });

      console.log(`   Found ${images.length} images`);
    } catch (e) {
      console.error(`   Error: ${e.message}`);
      results.push({ url, error: e.message, images: [] });
    }
  }

  document.body.removeChild(iframe);

  // Download results
  const blob = new Blob([JSON.stringify({ posts: results }, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'collected_data.json';
  a.click();

  console.log('DONE! Data downloaded as collected_data.json');
  console.log(`Total: ${results.reduce((sum, p) => sum + (p.imageCount || 0), 0)} images from ${results.length} posts`);

  return results;
})();
