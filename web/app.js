const $ = (id) => document.getElementById(id);
let all = [];

function element(tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  return node;
}

function render() {
  const term = $("search").value.toLowerCase();
  const list = all.filter((v) =>
    (!$("ransom").checked || v.ransomware) &&
    `${v.cve} ${v.vendor} ${v.product} ${v.name}`.toLowerCase().includes(term));

  const counts = {};
  for (const v of list) counts[v.vendor] = (counts[v.vendor] || 0) + 1;
  const top = Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, 8);
  $("vendors").replaceChildren(...top.map(([name, n]) => {
    const bar = element("div", `${name}: ${n}`);
    bar.style.width = `${Math.max(20, (n / top[0][1]) * 100)}%`;
    return bar;
  }));

  $("rows").replaceChildren(...list.slice(0, 100).map((v) => {
    const tr = document.createElement("tr");
    for (const value of [v.score, v.cve, v.vendor, v.product, v.name, v.added]) {
      tr.append(element("td", value));
    }
    return tr;
  }));
  $("status").textContent = `${list.length} αποτελέσματα (εμφανίζονται έως 100)`;
}

fetch("data.json")
  .then((response) => response.json())
  .then((data) => { all = data; render(); })
  .catch(() => { $("status").textContent = "Τρέξε πρώτα: python radar.py"; });

$("search").addEventListener("input", render);
$("ransom").addEventListener("change", render);
